from watch import river
from watch.config import ALERT_LEVEL, HISTORY_DAYS, RIVER, STATION


def history():
    recent = river.days()["oxygen"].dropna().tail(HISTORY_DAYS)
    return [{"d": str(date.date()), "v": round(float(value), 2)} for date, value in recent.items()]


def forecast():
    return {
        "date": str(river.forecast_day().date()),
        "oxygen": river.forecast_value(),
        "miss": river.trained().miss,
    }


def build_status():
    last = river.days().iloc[-1]
    return {
        "river": RIVER,
        "station": STATION,
        "last_date": str(river.last_day().date()),
        "latest": {"oxygen": float(last["oxygen"]), "temp": float(last["temp"])},
        "forecast": forecast(),
        "rival": river.rival(),
        "model_miss": river.trained().miss,
        "days_tested": river.trained().exam_days,
        "threshold": ALERT_LEVEL,
        "min_since_2021": float(river.days()["oxygen"].min()),
        "history": history(),
    }
