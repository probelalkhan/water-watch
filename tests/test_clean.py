def test_one_row_per_day(days):
    assert len(days) == 2166


def test_first_and_last_day(days):
    assert str(days.index[0].date()) == "2021-01-01"
    assert str(days.index[-1].date()) == "2026-12-06"
