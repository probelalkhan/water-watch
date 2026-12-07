from watch import parse, usgs


def test_columns_are_named():
    table = parse.parse(usgs.backup_text())
    assert list(table.columns) == ["date", "temp", "flow", "cond", "oxygen"]


def test_numbers_are_numbers():
    table = parse.parse(usgs.backup_text())
    assert table["oxygen"].dtype == "float64"
