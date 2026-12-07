from dataclasses import dataclass

from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.neural_network import MLPRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from watch.clues import build_table
from watch.config import FIRST_EXAM_DAY, LAST_LEARNING_DAY


@dataclass
class Forecaster:
    network: object
    miss: float
    learning_days: int
    exam_days: int

    def predict(self, clues):
        return float(self.network.predict(clues)[0])


def new_network():
    network = MLPRegressor(hidden_layer_sizes=(16, 8), learning_rate_init=0.003, max_iter=150, random_state=42)
    return TransformedTargetRegressor(make_pipeline(StandardScaler(), network), transformer=StandardScaler())


def split_clues_and_answer(part):
    return part.drop(columns="answer"), part["answer"]


def train(days):
    table = build_table(days)
    learning, exam = table.loc[:LAST_LEARNING_DAY], table.loc[FIRST_EXAM_DAY:]
    network = new_network().fit(*split_clues_and_answer(learning))
    exam_clues, exam_answer = split_clues_and_answer(exam)
    miss = mean_absolute_error(exam_answer, network.predict(exam_clues))
    return Forecaster(network, miss, len(learning), len(exam))
