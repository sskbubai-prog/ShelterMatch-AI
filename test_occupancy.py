from datetime import datetime, timezone, timedelta

from types import SimpleNamespace

from app.services.provenance import (
    occupancy_state,
    available_capacity
)


def make_shelter(
    occupancy=100,
    capacity=500,
    updated=None
):

    return SimpleNamespace(

        occupancy=occupancy,

        capacity=capacity,

        occupancy_updated=updated,

        status="open"

    )


def test_unknown_occupancy():

    shelter = make_shelter(
        occupancy=None
    )

    assert occupancy_state(shelter) == "unknown"

    assert available_capacity(shelter) == 0


def test_stale_occupancy():

    old_date = datetime.now(
        timezone.utc
    ) - timedelta(days=2)

    shelter = make_shelter(
        occupancy=100,
        updated=old_date
    )

    assert occupancy_state(shelter) == "stale"

    assert available_capacity(shelter) == 0


def test_full_shelter():

    shelter = make_shelter(
        occupancy=500,
        updated=datetime.now(timezone.utc)
    )

    assert occupancy_state(shelter) == "full"

    assert available_capacity(shelter) == 0


def test_available_capacity():

    shelter = make_shelter(
        occupancy=100,
        capacity=500,
        updated=datetime.now(timezone.utc)
    )

    assert available_capacity(shelter) == 400