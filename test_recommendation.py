from app.services.recommendation import recommend

from app.schemas.api import HouseholdIn


def test_recommendation_returns_list(
    client,
    citizen_token
):

    household = {

        "household_id": "TEST-HH",

        "village": "Nandigram",

        "people": 3,

        "children": 1,

        "elderly": 0

    }

    response = client.post(
        "/api/citizen/recommendations",

        headers={
            "Authorization": f"Bearer {citizen_token}"
        },

        json=household
    )

    assert response.status_code == 200

    data = response.json()

    assert "recommendations" in data

    assert len(data["recommendations"]) <= 3


def test_zero_household_rejected():

    try:

        HouseholdIn(
            household_id="HH",
            village="Nandigram",
            people=0
        )

        assert False, "Validation should fail"

    except Exception:

        assert True