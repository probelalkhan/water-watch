import io

import pandas as pd

PARAMETERS = {"00010": "temp", "00060": "flow", "00095": "cond", "00300": "oxygen"}


def read_table(raw_text):
    lines = [line for line in raw_text.splitlines() if not line.startswith("#")]
    return pd.read_csv(io.StringIO("\n".join([lines[0]] + lines[2:])), sep="\t")


def column_name(column):
    for code, name in PARAMETERS.items():
        if code in column and not column.endswith("_cd"):
            return name


def pick_columns(table):
    names = {column: column_name(column) for column in table.columns if column_name(column)}
    names["datetime"] = "date"
    return table[list(names)].rename(columns=names)


def parse(raw_text):
    table = pick_columns(read_table(raw_text))
    numbers = table.drop(columns="date").apply(pd.to_numeric, errors="coerce")
    return pd.DataFrame({"date": pd.to_datetime(table["date"])}).join(numbers)
