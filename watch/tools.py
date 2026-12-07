from watch import river
from watch.config import ALERT_LEVEL


def short_date(date):
    return f"{date.day} {date:%b}"


def latest_reading() -> str:
    """Return the latest measured oxygen (mg/L) and water temperature (degrees C) of the river."""
    row = river.days().iloc[-1]
    return f"{row['oxygen']:.1f} mg/L and {row['temp']:.1f} °C on {short_date(river.last_day())}."


def forecast_next_week() -> str:
    """Return the forecast of dissolved oxygen (mg/L) seven days after the latest reading, with its typical miss."""
    miss = river.trained().miss
    return f"About {river.forecast_value():.1f} mg/L on {short_date(river.forecast_day())}, give or take {miss:.1f}."


def scoreboard() -> str:
    """Return how often the forecast misses compared with the simple guess that next week equals today."""
    model = river.trained()
    return (f"Same as today missed by {river.rival():.2f}. "
            f"The model missed by {model.miss:.2f}, on {model.exam_days} days.")


def check_alert(level: float = ALERT_LEVEL) -> str:
    """Check the forecast against an alert level in mg/L and say whether to raise an alert."""
    value = river.forecast_value()
    if value < level:
        return f"Alert. {value:.1f} is below {level:.1f}."
    return f"No alert. {value:.1f} is above {level:.1f}."


TOOLS = [latest_reading, forecast_next_week, scoreboard, check_alert]
