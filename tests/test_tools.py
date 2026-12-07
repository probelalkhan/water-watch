import pytest

from watch import tools


@pytest.mark.parametrize("tool", tools.TOOLS)
def test_every_tool_returns_a_sentence(tool):
    assert isinstance(tool(), str)


def test_forecast_names_a_number_and_a_date():
    assert "mg/L on 13 Dec" in tools.forecast_next_week()


def test_alert_depends_on_the_level():
    assert tools.check_alert(8.0).startswith("No alert")
    assert tools.check_alert(20.0).startswith("Alert")
