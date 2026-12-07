import ctypes
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from project import VENV, venv_executable

MODEL_NAME = "gemma-4-e2b"
MODEL_FILE = "gemma-4-E2B-it.litertlm"
NEEDED_GB = 6
ATTEMPTS = 3
PACKAGES = "pandas, sklearn, google.adk, litellm, fastapi, uvicorn, dotenv"
WINDOWS = os.name == "nt"
MY_APP = HERE / "my-app"


def say(text=""):
    print(text, flush=True)


def keep_awake():
    try:
        if WINDOWS:
            ctypes.windll.kernel32.SetThreadExecutionState(ctypes.c_uint(0x80000001))
        elif shutil.which("caffeinate"):
            subprocess.Popen(["caffeinate", "-i", "-w", str(os.getpid())])
    except (OSError, AttributeError):
        say("Could not stop the computer from sleeping. Keep it awake yourself.")


def free_gb():
    return shutil.disk_usage(ROOT).free / 1024 ** 3


def run(command):
    return subprocess.run([str(part) for part in command], cwd=ROOT).returncode == 0


def quiet(command):
    result = subprocess.run([str(part) for part in command], cwd=ROOT, capture_output=True, text=True)
    return result.returncode == 0, result.stdout


def packages_work():
    if not VENV.exists():
        return False
    return quiet([venv_executable("python"), "-c", f"import {PACKAGES}"])[0]


def model_is_ready():
    program = venv_executable("litert-lm")
    return program.exists() and MODEL_NAME in quiet([program, "list"])[1]


def usb_roots():
    if WINDOWS:
        return [Path(f"{letter}:/") for letter in "DEFGHIJKLMNOPQRSTUVWXYZ"]
    return sorted(Path("/Volumes").glob("*")) if Path("/Volumes").exists() else []


def search_places():
    home = Path.home()
    folders = [Path.cwd(), HERE, ROOT, home / "Downloads", home / "Desktop", home / "Documents",
               home / "OneDrive" / "Desktop", home / "OneDrive" / "Downloads"]
    return folders + usb_roots()


def find_model_file(given):
    places = [Path(given)] if given else []
    places += [place / MODEL_FILE for place in search_places()]
    return next((str(path) for path in places if path.is_file()), None)


def install_packages():
    if packages_work():
        say("Packages are already installed.")
        return True
    say("Installing the packages. This takes a few minutes.")
    return run([sys.executable, ROOT / "install.py"]) and packages_work()


def get_model(given):
    if model_is_ready():
        say("The model is already on this computer.")
        return True
    local = find_model_file(given)
    command = [sys.executable, ROOT / "get_model.py"] + ([local] if local else [])
    say(f"Found the model file at {local}" if local else "Downloading the model, about 2.4 GB. Keep this window open.")
    for attempt in range(1, ATTEMPTS + 1):
        if run(command) and model_is_ready():
            return True
        say(f"The model did not finish (try {attempt} of {ATTEMPTS}).")
    return False


def check_disk():
    say(f"Free disk space: {free_gb():.1f} GB. Needed: about {NEEDED_GB} GB.")
    return free_gb() >= NEEDED_GB


def prepare_workspace():
    MY_APP.mkdir(exist_ok=True)
    lines = [f"python={venv_executable('python')}", f"litert-lm={venv_executable('litert-lm')}"]
    (MY_APP / "environment.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return True


def step(number, total, title, action):
    say()
    say(f"[{number}/{total}] {title}")
    try:
        done = action()
    except (OSError, subprocess.SubprocessError) as error:
        say(f"Stopped by an error: {error}")
        done = False
    say("Done." if done else "NOT DONE. Read the messages above.")
    return done


def report(results):
    say()
    say("Summary")
    for title, done in results:
        say(f"  {'OK     ' if done else 'MISSING'}  {title}")
    say()
    if all(done for _, done in results):
        say("The computer is ready.")
    else:
        say("Something is missing. Fix it, then run this file again. It skips what is done.")
        say("If you cannot fix it, ask for help and show this screen.")
    say("Still to do by hand: install Antigravity and sign in (see specs/00-setup.md).")


def main():
    given = sys.argv[1] if len(sys.argv) > 1 else None
    say("Getting this computer ready. It takes 10 to 25 minutes. Keep it plugged in and keep this window open.")
    keep_awake()
    steps = [("Enough disk space", check_disk), ("Python packages", install_packages), ("Project folder", prepare_workspace), ("Gemma 4 model", lambda: get_model(given))]
    results = []
    for number, (title, action) in enumerate(steps, 1):
        if not step(number, len(steps), title, action):
            results.append((title, False))
            break
        results.append((title, True))
    report(results + [(title, False) for title, _ in steps[len(results):]])
    sys.exit(0 if all(done for _, done in results) and len(results) == len(steps) else 1)


main()
