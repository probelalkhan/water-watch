import subprocess

from project import ROOT, venv_executable


def main():
    try:
        subprocess.run([str(venv_executable("python")), "-m", "watch.server"], cwd=ROOT)
    except KeyboardInterrupt:
        print("Stopped.")


main()
