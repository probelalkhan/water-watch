# Phase 3: Tools and Agent

Two parts. Check part A before you build part B.

**The idea:** A tool is a plain Python function that a model is allowed to call. The model never sees your code. It sees the name, the arguments and the docstring. An agent is a model that calls tools in a loop: it picks a tool, Python runs it, the model reads the result, and then it answers or calls another tool. The instruction is the rulebook, and a small model needs clear rules.

## Predict

First, say out loud what phase 2 hands to this phase. Then answer on paper:

1. An AI model has four functions to choose from. Which parts of a function does it read to decide whether to call it?
2. A user asks "Should I be worried?". How many tool calls will the model make, and which ones?

## Plan

Give the agent the prompt from the README. Read its plan. Approve it when it matches the two parts below.

## Part A: Tools

### It must

Write four functions with these exact names. Each takes no arguments, except the last. Each returns one short plain sentence as text, with units, because the model reads the sentence back and uses it in its answer.

| Function | Returns, for example |
| --- | --- |
| `latest_reading()` | `11.3 mg/L and 9.6 °C on 6 Dec.` |
| `forecast_next_week()` | `About 12.6 mg/L on 13 Dec, give or take 0.6.` |
| `scoreboard()` | `Same as today missed by 0.84. The model missed by 0.61, on 333 days.` |
| `check_alert(level: float = 8.0)` | `No alert. 12.6 is above 8.0.` or `Alert. 7.2 is below 8.0.` |

- Every function has type hints and a one sentence docstring that says what it returns and when to use it. The model reads these docstrings to decide when to call each function.
- Put the four functions in one list so part B can take them.
- Dates are written like `13 Dec`. Numbers have one decimal, except the scoreboard, which has two.

### It must not

- Return a table, a dictionary or anything the model has to decode. One sentence.

### Done when

Call each function from the terminal, one at a time.

- Your four sentences match the examples above, apart from tiny rounding.
- `check_alert(level=13)` says `Alert. 12.6 is below 13.0.`

## Part B: Agent

### It must

- Use Google ADK, version 2.16.0. Build an `Agent` with a name, a model, an instruction and your four tools. Run it with a `Runner` and an in-memory session service.
- The model is Gemma 4 running on your laptop. LiteRT-LM serves it with an OpenAI style interface at `http://127.0.0.1:9379/v1`, model id `gemma-4-e2b`. Connect to it through ADK's `LiteLlm` with the model name `openai/gemma-4-e2b` and the API key `local`. If the server is not running, start it with `litert-lm serve --port 9379`, using the litert-lm program in `my-app/environment.txt`.
- Write the first version of the instruction with only these rules:
  - Answer questions about this one river, using the tools you are given.
  - Always call a tool before you give any number. Never invent a reading.
  - Give the typical miss with every forecast.
  - Say a forecast is a guess, not a promise.
  - If asked about anything else, say you only know this river.
  - Quote the numbers from the tool exactly.
  - Keep answers to two or three sentences.
- Give the page one function: `ask(question)`. It returns the answer text and the list of tool calls in order. Each call has its name with arguments, and the sentence it returned.
- Add a tiny way to ask a question from the terminal.

### It must not

- Hide the tool calls. Phase 4 needs them.

### Done when

The first reply is slow because the model has to load. Expect 10 to 40 seconds on a laptop, less after that. Ask these four, and read the tool calls while you wait for the next answer.

1. "What will the oxygen be next week?" It calls `forecast_next_week` and the answer says 12.6 and the miss.
2. "How good is this forecast?" It calls `scoreboard` and the answer gives both 0.84 and 0.61.
3. "Should I be worried?" It calls `forecast_next_week` and then `check_alert`, without asking you for a level.
4. "Who will win the cricket match?" No tool call. It says it only knows this river.

A small model slips. If question 2 or 3 fails, you have found the real lesson of this phase. Do not copy a fix. Add one sentence to the instruction, run the question again, and see what changes.

When you have tried, open the hint:

<details>
<summary>Hint: the two sentences the reference app needed</summary>

- For questions about worry or risk, call `forecast_next_week` and then `check_alert` with level 8.0, without asking the user for a level.
- For questions about how good the forecast is, call `scoreboard` and give both numbers.

</details>

## Explain

Say each answer out loud first. Then check it with the agent.

1. A user asks "How good is this forecast?". Which function should the model call, and why?
2. Why does `forecast_next_week` say "give or take 0.6" every time?
3. The answer sounded sure of itself. What on screen tells you whether to trust it?
4. Try one change. Delete "Always call a tool before you give any number". Ask the next-week question. Predict first. Put the rule back.

## Stretch

- Add a fifth tool, for example `flow_today()`. You will see in phase 4 how little else has to change.
- Add a model chooser: the local model, and Gemini when a key is set. Run the same four questions on both. Which one slips?
