from urllib.request import urlopen

from watch.config import BACKUP_FILE, USGS_URL


def download_text():
    with urlopen(USGS_URL, timeout=30) as response:
        return response.read().decode("utf-8")


def backup_text():
    return BACKUP_FILE.read_text(encoding="utf-8")


def load_raw_text(live=True):
    if not live:
        return backup_text()
    try:
        return download_text()
    except OSError:
        return backup_text()
