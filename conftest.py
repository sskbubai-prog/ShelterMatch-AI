import pytest

from fastapi.testclient import TestClient

from app.main import app


@pytest.fixture
def client():

    with TestClient(app) as test_client:

        yield test_client


@pytest.fixture
def citizen_token(client):

    response = client.post(
        "/api/auth/login",
        json={
            "username": "citizen",
            "password": "Demo123!"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]


@pytest.fixture
def control_token(client):

    response = client.post(
        "/api/auth/login",
        json={
            "username": "control",
            "password": "Demo123!"
        }
    )

    assert response.status_code == 200

    return response.json()["access_token"]