import shutil
import subprocess
import sys
from glob import glob

from project import ROOT, VENV, venv_executable

NEEDED = (3, 11)
NAMES = ["python3.14", "python3.13", "python3.12", "python3.11", "python3", "python"]
EXTRA_PLACES = ["/Library/Frameworks/Python.framework/Versions/3.*/bin/python3", "/opt/homebrew/bin/python3.*"]


def version_of(python):
    code = "import sys; print(sys.version_info[0], sys.version_info[1])"
    result = subprocess.run([str(python), "-c", code], capture_output=True, text=True)
    major, minor = result.stdout.split()
    return int(major), int(minor)


def is_new_enough(python):
    try:
        return version_of(python) >= NEEDED
    except (OSError, ValueError):
        return False


def candidates():
    found = [shutil.which(name) for name in NAMES]
    extra = [path for pattern in EXTRA_PLACES for path in sorted(glob(pattern), reverse=True)]
    return [path for path in found + extra if path]


def find_python():
    return next((python for python in [sys.executable] + candidates() if is_new_enough(python)), None)


def explain_missing_python():
    print("This computer has no Python 3.11 or newer.")
    print("Install the latest Python from https://www.python.org/downloads/")
    print("On Windows tick 'Add python.exe to PATH' in the installer.")
    print("Then open a new terminal in this folder and run this file again.")


def remove_old_venv():
    if VENV.exists() and not is_new_enough(venv_executable("python")):
        print("Removing the old .venv, it was made with a Python that is too old.")
        shutil.rmtree(VENV)


def run(command, message):
    print(message, flush=True)
    subprocess.run([str(part) for part in command], check=True, cwd=ROOT)


def build(python):
    remove_old_venv()
    if not VENV.exists():
        run([python, "-m", "venv", VENV], "Making the .venv folder...")
    run([venv_executable("python"), "-m", "pip", "install", "-r", "requirements.txt"], "Installing packages, this takes a minute or two...")
    run([venv_executable("python"), "-m", "pytest", "-q"], "Packages installed. Running the tests, about 20 seconds, do not close the window...")


def main():
    python = find_python()
    if python is None:
        explain_missing_python()
        sys.exit(1)
    print(f"Using {python}")
    build(python)
    print("Ready. Next: get the model with get_model.py, then start the app with start.py")


main()
