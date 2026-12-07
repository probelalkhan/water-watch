# Phase 4: Page

**The idea:** Show the tool calls, and a person can judge the answer. It is also how you catch a small model that slips.

## Predict

First, say out loud what phase 3 hands to this phase.

Sketch your page on paper in 60 seconds. Draw only the parts listed under "The page must show". Where does the chat go? Where do the tool calls go? Do not look at the reference app.

## Plan

Give the agent the prompt from the README. Read its plan. Approve it when it covers the server and the page.

## Build

### The server must

- Use FastAPI, on port 8000. It serves the page files and two routes.
- `GET /api/status` returns this JSON:

```json
{
  "river": "Potomac River, near Washington DC",
  "station": "01646500",
  "last_date": "2026-12-06",
  "latest": {"oxygen": 11.3, "temp": 9.6},
  "forecast": {"date": "2026-12-13", "oxygen": 12.56, "miss": 0.61},
  "rival": 0.84,
  "model_miss": 0.61,
  "days_tested": 333,
  "threshold": 8.0,
  "history": [{"d": "2026-12-06", "v": 11.3}]
}
```

`history` holds the last 90 days of oxygen, one entry per day.

- `POST /api/ask` takes `{"question": "..."}` and returns:

```json
{
  "text": "The forecast is about 12.6 mg/L on 13 Dec, give or take 0.6. It is a guess, not a promise.",
  "calls": [["forecast_next_week()", "About 12.6 mg/L on 13 Dec, give or take 0.6."]]
}
```

`calls` is a list of `[name, result]` pairs, in the order the agent made them. When the model fails, return a readable message in `text`, an empty `calls`, and a failure status code.

- One command starts everything. It starts the local model server first if it is not running.

### The page must show

- A chat. It has a text box, and one starter button with the question "What will the oxygen be next week?".
- In every answer, the tool calls come before the answer text. Each call shows its name and what it returned.
- A "thinking" sign while the model works, and a readable message when it fails.
- The latest reading, the forecast with its typical miss, and the scoreboard with the free guess and the network side by side.
- A chart of the last 90 days of oxygen.
- A line saying the data comes from the U.S. Geological Survey, station 01646500, and is provisional.

### Yours to choose

Layout, colours, fonts, words, extras. Ask the agent for two different designs and pick one, or build yours from your sketch. Plain HTML, CSS and JavaScript. No build tools.

## Done when

- At http://127.0.0.1:8000, click the starter button. Within about 40 seconds you see `forecast_next_week()` and its result, then the answer.
- The side panel shows 11.3, 12.6 give or take 0.6, and 0.84 against 0.61. The chart shows 90 days.
- Ask "Should I be worried?". Two calls appear.
- Break the model name in your code on purpose and ask again. You see a readable error, not a blank page. Fix it back.

## Explain

1. You want a fifth tool. Which parts change, and which do not? Hint: why does the page not care how many tools there are?
2. A friend says "the AI forecasts the river". What do you tell them?

## Stretch

- A model chooser in the page.
- A second river. Change the station and see what breaks.
- Write one test for each of the free guess and network numbers.
