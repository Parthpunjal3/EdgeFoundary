
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from services.api.app.main import app
from services.api.app.db.database import Base
from services.api.app.db.session import get_db

# Register all SQLAlchemy models
from services.api.app.models.scenario import Scenario
from services.api.app.models.scenario_version import ScenarioVersion
from services.api.app.models.project import Project
from services.api.app.models.user import User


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
            "name": "Scenario Test Project",
            "description": "Project for scenario testing"
        }
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_test_scenario(client, headers):
    project_id = create_project(client, headers)

    response = client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "Version Test Scenario",
            "description": "Testing scenario versions"
        }
    )

    assert response.status_code == 201

    return response.json()["id"]


def create_version_payload(description, vehicle_count):
    return {
        "schema_version": "1.0",
        "configuration": {
            "schema_version": "1.0",
            "name": "Version Test Scenario",
            "description": description,
            "traffic": {
                "vehicle_count": vehicle_count,
                "pedestrian_count": 2
            }
        }
    }


# --------------------------------------------------
# Scenario CRUD Tests
# --------------------------------------------------

def test_member_create_scenario(client):
    headers = create_user_and_login(
        client,
        "scenario1@example.com"
    )

    project_id = create_project(client, headers)

    response = client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "Test Driving Scenario",
            "description": "Testing scenario creation"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test Driving Scenario"
    assert response.json()["project_id"] == project_id
    assert response.json()["status"] == "draft"


def test_member_get_own_scenarios(client):
    headers = create_user_and_login(
        client,
        "scenario2@example.com"
    )

    project_id = create_project(client, headers)

    client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "My Scenario",
            "description": "My own scenario"
        }
    )

    response = client.get(
        "/api/v1/scenarios/",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "My Scenario"


def test_member_get_single_scenario(client):
    headers = create_user_and_login(
        client,
        "scenario3@example.com"
    )

    project_id = create_project(client, headers)

    create_response = client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "Single Scenario",
            "description": "Testing single scenario retrieval"
        }
    )

    scenario_id = create_response.json()["id"]

    response = client.get(
        f"/api/v1/scenarios/{scenario_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["id"] == scenario_id


def test_member_cannot_access_other_user_scenario(client):
    owner_headers = create_user_and_login(
        client,
        "scenario_owner@example.com"
    )

    other_headers = create_user_and_login(
        client,
        "scenario_other@example.com"
    )

    project_id = create_project(client, owner_headers)

    scenario_response = client.post(
        "/api/v1/scenarios/",
        headers=owner_headers,
        json={
            "project_id": project_id,
            "name": "Private Scenario",
            "description": "Owned by another user"
        }
    )

    scenario_id = scenario_response.json()["id"]

    response = client.get(
        f"/api/v1/scenarios/{scenario_id}",
        headers=other_headers
    )

    assert response.status_code == 404


def test_member_update_own_scenario(client):
    headers = create_user_and_login(
        client,
        "scenario_update@example.com"
    )

    project_id = create_project(client, headers)

    scenario_response = client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "Old Scenario",
            "description": "Old description"
        }
    )

    scenario_id = scenario_response.json()["id"]

    response = client.put(
        f"/api/v1/scenarios/{scenario_id}",
        headers=headers,
        json={
            "name": "Updated Scenario",
            "description": "Updated description",
            "status": "ready"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Scenario"
    assert response.json()["status"] == "ready"


def test_member_delete_own_scenario(client):
    headers = create_user_and_login(
        client,
        "scenario_delete@example.com"
    )

    project_id = create_project(client, headers)

    scenario_response = client.post(
        "/api/v1/scenarios/",
        headers=headers,
        json={
            "project_id": project_id,
            "name": "Scenario To Delete",
            "description": "Testing scenario deletion"
        }
    )

    scenario_id = scenario_response.json()["id"]

    response = client.delete(
        f"/api/v1/scenarios/{scenario_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Scenario deleted successfully"

    verify_response = client.get(
        f"/api/v1/scenarios/{scenario_id}",
        headers=headers
    )

    assert verify_response.status_code == 404


def test_member_cannot_create_scenario_in_other_user_project(client):
    owner_headers = create_user_and_login(
        client,
        "project_owner@example.com"
    )

    other_headers = create_user_and_login(
        client,
        "scenario_creator@example.com"
    )

    project_id = create_project(client, owner_headers)

    response = client.post(
        "/api/v1/scenarios/",
        headers=other_headers,
        json={
            "project_id": project_id,
            "name": "Unauthorized Scenario",
            "description": "This should not be allowed"
        }
    )

    assert response.status_code == 404


# --------------------------------------------------
# Scenario Version Tests
# --------------------------------------------------

def test_member_create_scenario_version(client):
    headers = create_user_and_login(
        client,
        "version_create@example.com"
    )

    scenario_id = create_test_scenario(client, headers)

    response = client.post(
        f"/api/v1/scenarios/{scenario_id}/versions",
        headers=headers,
        json=create_version_payload("First version", 5)
    )

    assert response.status_code == 201
    assert response.json()["scenario_id"] == scenario_id
    assert response.json()["version_number"] == 1
    assert response.json()["configuration"]["traffic"]["vehicle_count"] == 5


def test_scenario_versions_increment_and_preserve_history(client):
    headers = create_user_and_login(
        client,
        "version_history@example.com"
    )

    scenario_id = create_test_scenario(client, headers)

    first_response = client.post(
        f"/api/v1/scenarios/{scenario_id}/versions",
        headers=headers,
        json=create_version_payload("First version", 5)
    )

    second_response = client.post(
        f"/api/v1/scenarios/{scenario_id}/versions",
        headers=headers,
        json=create_version_payload("Second version", 10)
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 201

    assert first_response.json()["version_number"] == 1
    assert second_response.json()["version_number"] == 2

    history_response = client.get(
        f"/api/v1/scenarios/{scenario_id}/versions",
        headers=headers
    )

    assert history_response.status_code == 200

    history = history_response.json()

    assert len(history) == 2
    assert history[0]["version_number"] == 2
    assert history[1]["version_number"] == 1

    # Previous version must retain its original configuration
    assert history[1]["configuration"]["traffic"]["vehicle_count"] == 5
    assert history[0]["configuration"]["traffic"]["vehicle_count"] == 10


def test_member_cannot_access_other_user_scenario_versions(client):
    owner_headers = create_user_and_login(
        client,
        "version_owner@example.com"
    )

    other_headers = create_user_and_login(
        client,
        "version_other@example.com"
    )

    scenario_id = create_test_scenario(client, owner_headers)

    response = client.get(
        f"/api/v1/scenarios/{scenario_id}/versions",
        headers=other_headers
    )

    assert response.status_code == 404


def test_member_cannot_create_version_without_authentication(client):
    headers = create_user_and_login(
        client,
        "version_auth@example.com"
    )

    scenario_id = create_test_scenario(client, headers)

    response = client.post(
        f"/api/v1/scenarios/{scenario_id}/versions",
        json=create_version_payload("Unauthorized version", 5)
    )

    assert response.status_code == 401
