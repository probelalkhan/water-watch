# Water Watch

Ask a river how it is doing, in plain English, and see exactly which Python functions the AI called to answer you.

Water Watch is a small AI agent for learning. It reads real daily data from a U.S. Geological Survey gauge on the Potomac River, forecasts dissolved oxygen seven days ahead, and answers questions about it. The AI model runs on your own computer, so you need no account and no API key.

## The surprise: the AI does not forecast

A tiny neural network with 241 adjustable numbers makes the forecast. The language model only decides which function to call and then explains the result. That split is the whole idea of an agent: a model that picks tools, and plain code that does the work.

Ask "What will the oxygen be next week?" and the chat shows this before the answer:

```
forecast_next_week()
returned About 12.6 mg/L on 13 Dec, give or take 0.6.
```

## Does the forecast beat a simple guess?

The easy guess is "next week will be the same as today". On the 333 days of 2026 that the network never saw while learning, that guess misses by 0.84 mg/L on average. The network misses by about 0.61. It is a modest win on one river and one year, and the scoreboard on the page shows both numbers side by side so you can judge it yourself.

## Run it

You need about 3 GB of free disk space for the model, and an Apple Silicon Mac, a Windows PC or a Linux PC. The on-device model has no build for Intel Macs.

Open a terminal inside this folder and run three files. On a Mac or Linux write `python3`. On Windows write `py`.

```bash
python3 install.py
python3 get_model.py
python3 start.py
```

1. `install.py` finds a Python that is new enough (3.11 or newer), makes a private `.venv` folder, installs everything and runs the tests. If your Python is too old it tells you what to install. The Python that comes with a Mac is usually too old, so you may need the latest Python from [python.org](https://www.python.org/downloads/) first. Install it, open a new terminal, and run `install.py` again.
2. `get_model.py` downloads Gemma 4 E2B, about 2.4 GB, and adds it under the name `gemma-4-e2b`. Run it again later and it just says the model is already there. Already have the file from a friend or a pen drive? Give its path: `python3 get_model.py ./gemma-4-E2B-it.litertlm`.
3. `start.py` starts the app. Open http://127.0.0.1:8000 and ask your question. Press Ctrl+C in the terminal to stop it.

The model menu in the page lists every model you added, and the page has a short guide to adding one. A Gemini key in a `.env` file is an alternative, but your questions then go to Google. That route is not tested.

## Where to look in the code

| Idea | Files |
|---|---|
| Sense: get and tidy the data | `usgs.py`, `parse.py`, `clean.py` |
| Predict: clues, the simple rival, the network | `clues.py`, `rival.py`, `forecaster.py` |
| Act: the four tools and the agent that calls them | `tools.py`, `agent.py` |
| Everything around it | `river.py`, `models.py`, `local_server.py`, `server.py`, `web/` |

Every file is short and does one job. The tests in `tests/` check each part, so you can change something and know straight away if it broke.

## Try this

1. In `clues.py`, add the river flow as a fourth clue. Does the network's miss in `test_forecaster.py` go down?
2. In `config.py`, change the alert level. Which question changes its answer?
3. In `agent.py`, delete the line about worry and risk from the instruction and ask "Should I be worried?" again. What does the small model do?

## Build it yourself

The [starter-project](starter-project) folder holds only specs, no code. You use Antigravity to build the app phase by phase, and your result will look different from this one. Start with [starter-project/README.md](starter-project/README.md).

## The slides

The session slides are in the [slides](slides) folder, in two forms:

- [water-watch-slides.pdf](slides/water-watch-slides.pdf): every slide as a finished page, to read or print.
- [water-watch-slides.html](slides/water-watch-slides.html): the click-through version I present from. Download it and open it in Chrome. Press the right arrow to step through and `F` for full screen.

## Limits

- One river, one test year. Do not trust it for anything real.
- The 8.0 mg/L alert level is a demo setting, not a health standard.
- The small model sometimes picks the wrong tool or words an answer clumsily. Reading the tool calls is how you catch that.
- Data comes from the [U.S. Geological Survey](https://waterdata.usgs.gov/monitoring-location/01646500/), station 01646500. Readings are provisional and can be revised. A backup copy in `data/` lets everything run offline. To download fresh data, set `WATER_WATCH_LIVE=1` before running `start.py`: `WATER_WATCH_LIVE=1 python3 start.py` on a Mac, or `$env:WATER_WATCH_LIVE=1` and then `py start.py` in PowerShell.
- Built and tested on an Apple Silicon Mac with Python 3.14. The three scripts use no Mac-only commands and the packages publish Windows builds, but I have not run them on a Windows PC.

## Who made this

Water Watch was built for a hands-on session by [Belal Khan](https://simplifiedcoding.net/belal-khan), Google Developer Expert for Android and the creator of Simplified Coding, where he teaches Android and AI for free.
