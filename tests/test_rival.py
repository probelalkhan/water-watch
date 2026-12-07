from watch.rival import rival_miss


def test_rival_miss(days):
    assert round(rival_miss(days), 2) == 0.84
