from watch.clues import build_table


def test_first_of_october_row(days):
    row = build_table(days).loc["2026-10-01"]
    assert round(row["oxygen_today"], 1) == 9.2
    assert round(row["oxygen_yesterday"], 1) == 9.4
    assert round(row["water_temp"], 1) == 21.4
    assert round(row["answer"], 1) == 9.3
