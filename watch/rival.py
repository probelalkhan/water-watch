from sklearn.metrics import mean_absolute_error

from watch.clues import build_answer
from watch.config import FIRST_EXAM_DAY


def exam_days(days):
    answer = build_answer(days)
    return days.loc[FIRST_EXAM_DAY:].join(answer).dropna(subset=["oxygen", "answer"])


def rival_miss(days):
    exam = exam_days(days)
    return mean_absolute_error(exam["answer"], exam["oxygen"])
