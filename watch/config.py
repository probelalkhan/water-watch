import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKUP_FILE = ROOT / "data" / "potomac_daily.rdb"
MODELS_FOLDER = ROOT / "models"
WEB_FOLDER = ROOT / "web"

STATION = "01646500"
RIVER = "Potomac River, near Washington DC"
START_DATE = "2021-01-01"
USGS_URL = (
    "https://waterservices.usgs.gov/nwis/dv/?format=rdb&sites=" + STATION
    + "&parameterCd=00010,00060,00095,00300&statCd=00003&startDT=" + START_DATE
)

DAYS_AHEAD = 7
LAST_LEARNING_DAY = "2025-12-31"
FIRST_EXAM_DAY = "2026-01-01"
ALERT_LEVEL = 8.0
HISTORY_DAYS = 90

LOCAL_SERVER_URL = "http://127.0.0.1:9379/v1"
LOCAL_SERVER_PORT = 9379
CLOUD_MODEL = "gemini-2.5-flash"
PAGE_PORT = 8000
USE_LIVE_DATA = os.getenv("WATER_WATCH_LIVE") == "1"
