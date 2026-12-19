def test_valid_login(client):

    response = client.post(
        "/api/auth/login",
        json={
            "username": "citizen",
            "password": "Demo123!"
        }
    )

    assert response.status_code == 200

    assert "access_token" in response.json()


def test_invalid_login(client):

    response = client.post(
        "/api/auth/login",
        json={
            "username": "citizen",
            "password": "WrongPassword"
        }
    )

    assert response.status_code == 401


def test_profile(client, citizen_token):

    response = client.get(
        "/api/auth/me",
        headers={
            "Authorization": f"Bearer {citizen_token}"
        }
    )

    assert response.status_code == 200

    assert response.json()["role"] == "citizen"