
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from services.api.app.main import app
from services.api.app.db.database import Base
from services.api.app.db.session import get_db

# Register required models
from services.api.app.models.evaluation import Evaluation
from services.api.app.models.simulation import Simulation
from services.api.app.models.scenario import Scenario
from services.api.app.models.project import Project
from services.api.app.models.user import User
from services.api.app.models.scenario_version import ScenarioVersion


# Separate in-memory SQLite test database
engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


def override_get_db():
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


def create_user_and_login(client, email):
    client.post(
        "/api/v1/auth/register",
        json={
            "name": "Test User",
            "email": email,
            "password": "TestPassword123"
        }
    )

    response = client.post(
        "/api/v1/auth/login",
        json={
            "email": email,
            "password": "TestPassword123"
        }
    )

    assert response.status_code == 200

    token = response.json()["access_token"]

    return {
        "Authorization": f"Bearer {token}"
    }


def create_project(client, headers):
    response = client.post(
        "/api/v1/projects/",
        headers=headers,
        json={
            "name": "Evaluation Test Project",
            "description": "Project for evaluation testing"
        }
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_scenario(client, headers):
    project_id = create_project(client, headers)

    response = client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "Evaluation Test Scenario",
            "description": "Scenario for evaluation testing"
        }
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_simulation(client, headers, scenario_id):
    response = client.post(
        "/api/v1/simulations/",
        headers=headers,
        json={
            "scenario_id": scenario_id,
            "name": "Evaluation Test Simulation",
            "configuration": {
                "environment": "CARLA",
                "map": "Town01"
            }
        }
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_evaluation(client, headers, simulation_id):
    return client.post(
        "/api/v1/evaluations/",
        headers=headers,
        json={
            "simulation_id": simulation_id,
            "model_name": "YOLOv8",
            "model_version": "1.0"
        }
    )


# --------------------------------------------------
# Evaluation CRUD Tests
# --------------------------------------------------

def test_member_create_evaluation(client):
    headers = create_user_and_login(
        client,
        "evaluation_create@example.com"
    )

    scenario_id = create_scenario(client, headers)
    simulation_id = create_simulation(
        client,
        headers,
        scenario_id
    )

    response = create_evaluation(
        client,
        headers,
        simulation_id
    )

    assert response.status_code == 201
    assert response.json()["simulation_id"] == simulation_id
    assert response.json()["model_name"] == "YOLOv8"
    assert response.json()["model_version"] == "1.0"
    assert response.json()["status"] == "pending"
    assert response.json()["metrics"] == {}


def test_member_get_own_evaluations(client):
    headers = create_user_and_login(
        client,
        "evaluation_list@example.com"
    )

    scenario_id = create_scenario(client, headers)
    simulation_id = create_simulation(
        client,
        headers,
        scenario_id
    )

    create_evaluation(
        client,
        headers,
        simulation_id
    )

    response = client.get(
        "/api/v1/evaluations/",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["model_name"] == "YOLOv8"


def test_member_get_single_evaluation(client):
    headers = create_user_and_login(
        client,
        "evaluation_single@example.com"
    )

    scenario_id = create_scenario(client, headers)
    simulation_id = create_simulation(
        client,
        headers,
        scenario_id
    )

    create_response = create_evaluation(
        client,
        headers,
        simulation_id
    )

    evaluation_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/evaluations/{evaluation_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["id"] == evaluation_id
    assert response.json()["simulation_id"] == simulation_id


# --------------------------------------------------
# Validation and Access Control Tests
# --------------------------------------------------

def test_member_cannot_create_evaluation_for_invalid_simulation(client):
    headers = create_user_and_login(
        client,
        "evaluation_invalid@example.com"
    )

    response = create_evaluation(
        client,
        headers,
        9999
    )

    assert response.status_code == 404


def test_member_cannot_access_other_user_evaluation(client):
    owner_headers = create_user_and_login(
        client,
        "evaluation_owner@example.com"
    )

    other_headers = create_user_and_login(
        client,
        "evaluation_other@example.com"
    )

    scenario_id = create_scenario(
        client,
        owner_headers
    )

    simulation_id = create_simulation(
        client,
        owner_headers,
        scenario_id
    )

    create_response = create_evaluation(
        client,
        owner_headers,
        simulation_id
    )

    evaluation_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/evaluations/{evaluation_id}",
        headers=other_headers
    )

    assert response.status_code == 404


def test_member_cannot_create_evaluation_for_other_user_simulation(client):
    owner_headers = create_user_and_login(
        client,
        "evaluation_sim_owner@example.com"
    )

    other_headers = create_user_and_login(
        client,
        "evaluation_sim_other@example.com"
    )

    scenario_id = create_scenario(
        client,
        owner_headers
    )

    simulation_id = create_simulation(
        client,
        owner_headers,
        scenario_id
    )

    response = create_evaluation(
        client,
        other_headers,
        simulation_id
    )

    assert response.status_code == 404


def test_member_cannot_get_evaluations_without_authentication(client):
    response = client.get(
        "/api/v1/evaluations/"
    )

    assert response.status_code == 401
