import pytest

from watch import clean, parse, usgs


@pytest.fixture(scope="session")
def days():
    return clean.clean(parse.parse(usgs.backup_text()))
