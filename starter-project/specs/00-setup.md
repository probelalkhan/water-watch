# Setup

Do this once, before you start building. The slow part is the 2.4 GB model download, so start step 2 first and do the rest while it runs.

## 1. Get the project

Clone the repository, or download it as a ZIP and unzip it. Open a terminal in the folder that contains `install.py` and `starter-project`.

## 2. Run the setup script

One script installs everything. It checks your disk space, installs the Python packages, and downloads the Gemma 4 model, which is 2.4 GB. It takes 10 to 25 minutes, Keep the laptop plugged in and keep the window open.

**Windows.** Open the `starter-project` folder and double-click `get_ready.bat`. If Python is missing, it installs Python with winget. When it says so, close the window and double-click `get_ready.bat` again.

**Mac.** Open a terminal in the folder that contains `starter-project` and run:

```
python3 starter-project/get_ready.py
```

The Python that comes with a Mac is often too old. If the script says so, install the latest Python from [python.org](https://www.python.org/downloads/), open a new terminal, and run it again.

At the end it prints a summary. Every line should say `OK`. If a line says `MISSING`, fix what the messages say and run the script again. It skips whatever is already done, so running it twice is safe.

**Got the model file on a pen drive or from a friend?** Leave `gemma-4-E2B-it.litertlm` in your Downloads folder, on your Desktop, or on the pen drive. The script finds it and skips the download. You can also give the path: `python3 starter-project/get_ready.py D:/gemma-4-E2B-it.litertlm`.

The on-device model has no build for Intel Macs, so the script cannot finish there.

When the script says the computer is ready, run the finished app once. On Windows write `py` instead of `python3`:

```
python3 start.py
```

Open the page it prints. Click "What will the oxygen be next week?". You should see a function call, then an answer. Stop the app with Ctrl+C. That page is the reference. Yours will look different.

## 3. Install Antigravity

Download Antigravity from [antigravity.google](https://antigravity.google) and sign in with your Google account. The menu names change between versions, so follow the current steps in the official [Getting Started codelab](https://codelabs.developers.google.com/getting-started-google-antigravity).

Create a new project and choose the `starter-project` folder. Do not choose the folder above it.

## 4. Test that it works

In the agent panel, type:

```
Read AGENTS.md and tell me, in your own words, the three most important rules you must follow.
```

If the agent answers with rules about building one phase at a time and asking you to explain, the rules are loaded. Antigravity reads `AGENTS.md` from the workspace folder. See the [rules page](https://antigravity.google/docs/rules) if it does not.

Antigravity has usage limits that depend on your plan. If you hit one, change the model in the agent panel.

## You are ready when

- The setup script ended with every line `OK`.
- The reference app answered a question on your laptop.
- The agent explained the rules back to you.
- You have pen and paper.
