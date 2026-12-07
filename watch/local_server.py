import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from urllib.request import urlopen

from watch.config import LOCAL_SERVER_PORT, LOCAL_SERVER_URL

WAIT_SECONDS = 30


def fetch_model_ids():
    with urlopen(LOCAL_SERVER_URL + "/models", timeout=2) as response:
        return [item["id"] for item in json.load(response)["data"]]


def list_model_ids():
    try:
        return fetch_model_ids()
    except OSError:
        return []


def is_running():
    try:
        fetch_model_ids()
        return True
    except OSError:
        return False


def find_command():
    beside_python = shutil.which("litert-lm", path=str(Path(sys.executable).parent))
    return beside_python or shutil.which("litert-lm")


def start():
    command = find_command()
    if command:
        subprocess.Popen([command, "serve", "--port", str(LOCAL_SERVER_PORT)],
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def ensure_running():
    if is_running():
        return
    start()
    for _ in range(WAIT_SECONDS):
        if is_running():
            return
        time.sleep(1)
