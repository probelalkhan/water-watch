import numpy as np
import pandas as pd

from watch.config import DAYS_AHEAD

CLUE_NAMES = ["oxygen_today", "oxygen_yesterday", "water_temp", "season_sin", "season_cos"]


def season_angle(days):
    return 2 * np.pi * days.index.day_of_year / 365.25


def build_clues(days):
    angle = season_angle(days)
    return pd.DataFrame({
        "oxygen_today": days["oxygen"],
        "oxygen_yesterday": days["oxygen"].shift(1),
        "water_temp": days["temp"],
        "season_sin": np.sin(angle),
        "season_cos": np.cos(angle),
    }, index=days.index)


def build_answer(days):
    return days["oxygen"].shift(-DAYS_AHEAD).rename("answer")


def build_table(days):
    return build_clues(days).join(build_answer(days)).dropna()


def todays_clues(days):
    return build_clues(days).iloc[[-1]]
