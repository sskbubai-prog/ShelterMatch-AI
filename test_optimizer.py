from app.services.optimizer import assign_households


def test_household_assignment():

    households = [

        {
            "household_id": "HH-1",
            "people": 4
        }

    ]

    shelters = [

        {
            "id": 1,
            "available": 10,
            "distance_km": 2,
            "road_status": "verified_safe"
        }

    ]

    result = assign_households(
        households,
        shelters
    )

    assert result["assigned_people"] == 4

    assert result["unmet_people"] == 0

    assert result["capacity_violations"] == 0


def test_capacity_constraint():

    households = [

        {
            "household_id": "HH-1",
            "people": 10
        }

    ]

    shelters = [

        {
            "id": 1,
            "available": 5,
            "distance_km": 1,
            "road_status": "verified_safe"
        }

    ]

    result = assign_households(
        households,
        shelters
    )

    assert result["assigned_people"] == 0

    assert result["unmet_people"] == 10


def test_unknown_road_not_used():

    households = [

        {
            "household_id": "HH-2",
            "people": 3
        }

    ]

    shelters = [

        {
            "id": 1,
            "available": 20,
            "distance_km": 1,
            "road_status": "unknown"
        }

    ]

    result = assign_households(
        households,
        shelters
    )

    assert result["assigned_people"] == 0

    assert result["unmet_people"] == 3