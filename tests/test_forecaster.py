from watch import forecaster
from watch.rival import rival_miss


def test_day_counts(days):
    result = forecaster.train(days)
    assert result.learning_days == 1825
    assert result.exam_days == 333


def test_model_beats_the_rival(days):
    result = forecaster.train(days)
    assert result.miss < 0.75
    assert result.miss < rival_miss(days)
