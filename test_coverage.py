from app.services.coverage import coverage_summary


def test_empty_village_list():

    result = coverage_summary(
        [],
        []
    )

    assert result["total_population"] == 0

    assert result["potential_coverage_percent"] == 0


def test_no_shelter():

    class Village:

        name = "Demo Village"

        block = "Demo Block"

        population = 1000

        lat = 21.7

        lon = 87.7

    result = coverage_summary(
        [Village()],
        []
    )

    assert result["villages"][0]["coverage_status"] == "coverage_gap"