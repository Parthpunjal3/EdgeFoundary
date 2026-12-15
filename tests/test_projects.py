
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from services.api.app.main import app
from services.api.app.db.database import Base
from services.api.app.db.session import get_db

from services.api.app.models.user import User
from services.api.app.models.project import Project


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


def test_member_create_project(client):
    headers = create_user_and_login(
        client,
        "member1@example.com"
    )

    response = client.post(
        "/api/v1/projects/",
        headers=headers,
        json={
            "name": "Test Project",
            "description": "Testing project creation"
        }
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Test Project"


def test_member_get_own_projects(client):
    headers = create_user_and_login(
        client,
        "member2@example.com"
    )

    client.post(
        "/api/v1/projects/",
        headers=headers,
        json={
            "name": "My Project",
            "description": "My own project"
        }
    )

    response = client.get(
        "/api/v1/projects/",
        headers=headers
    )

    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["name"] == "My Project"


def test_member_cannot_access_other_user_project(client):
    owner_headers = create_user_and_login(
        client,
        "owner@example.com"
    )

    other_headers = create_user_and_login(
        client,
        "other@example.com"
    )

    project_response = client.post(
        "/api/v1/projects/",
        headers=owner_headers,
        json={
            "name": "Private Project",
            "description": "Owned by another user"
        }
    )

    project_id = project_response.json()["id"]

    response = client.get(
        f"/api/v1/projects/{project_id}",
        headers=other_headers
    )

    assert response.status_code == 404


def test_member_update_own_project(client):
    headers = create_user_and_login(
        client,
        "update@example.com"
    )

    project_response = client.post(
        "/api/v1/projects/",
        headers=headers,
        json={
            "name": "Old Project Name",
            "description": "Old description"
        }
    )

    project_id = project_response.json()["id"]

    response = client.put(
        f"/api/v1/projects/{project_id}",
        headers=headers,
        json={
            "name": "Updated Project Name",
            "description": "Updated description"
        }
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Updated Project Name"


def test_member_delete_own_project(client):
    headers = create_user_and_login(
        client,
        "delete@example.com"
    )

    project_response = client.post(
        "/api/v1/projects/",
        headers=headers,
        json={
            "name": "Project To Delete",
            "description": "Testing deletion"
        }
    )

    project_id = project_response.json()["id"]

    response = client.delete(
        f"/api/v1/projects/{project_id}",
        headers=headers
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Project deleted successfully"
