def test_health_endpoint(client):

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json()["status"] == "ok"


def test_shelter_api(client, citizen_token):

    response = client.get(
        "/api/shelters/",
        headers={
            "Authorization": f"Bearer {citizen_token}"
        }
    )

    assert response.status_code == 200

    assert len(response.json()) >= 1


def test_invalid_household(client, citizen_token):

    response = client.post(
        "/api/citizen/recommendations",

        headers={
            "Authorization": f"Bearer {citizen_token}"
        },

        json={
            "household_id": "HH-001",
            "village": "Nandigram",
            "people": 0
        }
    )

    assert response.status_code == 422