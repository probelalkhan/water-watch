import subprocess
import sys

from project import venv_executable

MODEL_NAME = "gemma-4-e2b"
REPO = "litert-community/gemma-4-E2B-it-litert-lm"
FILE = "gemma-4-E2B-it.litertlm"


def litert(*arguments):
    return subprocess.run([str(venv_executable("litert-lm")), *arguments], capture_output=True, text=True)


def already_imported():
    return MODEL_NAME in litert("list").stdout


def import_command(arguments):
    if arguments:
        return ["import", arguments[0], MODEL_NAME]
    return ["import", "--from-huggingface-repo", REPO, FILE, MODEL_NAME]


def main():
    if already_imported():
        print(f"{MODEL_NAME} is already on this computer.")
        return
    print("Importing the model. The download is about 2.4 GB, so this takes a while.")
    subprocess.run([str(venv_executable("litert-lm")), *import_command(sys.argv[1:])], check=True)


main()
