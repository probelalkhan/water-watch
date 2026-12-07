from functools import lru_cache

import pandas as pd

from watch import clean, forecaster, parse, usgs
from watch.clues import todays_clues
from watch.config import DAYS_AHEAD, USE_LIVE_DATA
from watch.rival import rival_miss


@lru_cache(maxsize=1)
def days():
    return clean.clean(parse.parse(usgs.load_raw_text(live=USE_LIVE_DATA)))


@lru_cache(maxsize=1)
def trained():
    return forecaster.train(days())


def last_day():
    return days().index[-1]


def forecast_day():
    return last_day() + pd.Timedelta(days=DAYS_AHEAD)


def forecast_value():
    return trained().predict(todays_clues(days()))


def rival():
    return rival_miss(days())
