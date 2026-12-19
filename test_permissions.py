def test_citizen_cannot_access_control_room(
    client,
    citizen_token
):

    response = client.get(
        "/api/control/overview",
        headers={
            "Authorization": f"Bearer {citizen_token}"
        }
    )

    assert response.status_code == 403


def test_control_room_can_access_overview(
    client,
    control_token
):

    response = client.get(
        "/api/control/overview",
        headers={
            "Authorization": f"Bearer {control_token}"
        }
    )

    assert response.status_code == 200