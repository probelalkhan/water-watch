# Water Watch: the app you are building

A small AI agent for one river. You ask it a question in plain English. It decides which Python function to call, calls it, and answers with the result. The page shows every function call, so you can see what the AI did before you trust its answer.

The AI does not forecast. A tiny neural network does. The language model only picks the tool and explains what came back.

## What the finished app does

- Reads real daily data from the U.S. Geological Survey gauge on the Potomac River near Washington DC, from a backup file.
- Forecasts dissolved oxygen (mg/L) seven days after the latest reading, and says how far off it is typically.
- Scores that forecast against a free guess ("next week equals today") on days it never learned from.
- Lets a small AI model on your own laptop answer questions by calling four tools.
- Shows the chat, the tool calls, a scoreboard and a chart on one web page.

## The four phases

| Phase | Part | Job | Hands on |
| --- | --- | --- | --- |
| 1 | A Sense | Read the river file | One clean row for every day |
| 1 | B Clues | Turn history into clues | A table of clues and answers |
| 2 | A Rival | Score the free guess | The number to beat |
| 2 | B Forecaster | Train the tiny network | A forecast and its typical miss |
| 3 | A Tools | Wrap the numbers in four functions | Sentences the AI can read |
| 3 | B Agent | Let a model call the tools | An answer plus the calls it made |
| 4 | Page | Show it to a person | The finished app |

Each phase has its own spec in the specs folder. You can check every part alone before you build the next.

## Fixed: your app must match these

- Station 01646500, daily values from 2021-01-01 to 2026-12-06, from the backup file data/potomac_daily.rdb, which is already in this folder.
- Forecast horizon: 7 days.
- The network learns from days up to 2025-12-31 and is scored on days from 2026-01-01.
- Alert level: 8.0 mg/L. This is a demo value, not a health standard.
- Four tool functions with exactly these names: latest_reading, forecast_next_week, scoreboard, check_alert.
- Table columns: temp, flow, cond, oxygen, and clue columns oxygen_today, oxygen_yesterday, water_temp, season_sin, season_cos, answer.
- Python 3.11 or newer, with these packages already installed by the setup script (the Python is named in my-app/environment.txt): pandas, numpy, scikit-learn, google-adk 2.16.0, litellm 1.112.2, litert-lm 0.20.1, fastapi, uvicorn, python-dotenv.
- Local model: LiteRT-LM server on port 9379, model id gemma-4-e2b. Page: port 8000.
- The shapes of the two JSON responses in specs/04-page.md.

## Yours to choose

- How the page looks: layout, colours, fonts, wording, extras.
- File names and function names, except the fixed ones above.
- How you organise the code, as long as each file does one job.

Your app will look different from the reference app one folder up. That is expected and fine. It has to pass the checks in each spec.
