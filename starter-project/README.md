# Build Water Watch with Antigravity

You will build a small AI agent that forecasts the oxygen in a river and shows which Python functions the AI called to answer you. You describe each step. Antigravity writes the code. You check it and explain it back.

Your app will not look like mine, and that is fine. It has to do the same job, and each spec tells you how to check that.

## What you need

- A Windows PC, an Apple Silicon Mac or a Linux PC. The on-device model has no build for Intel Macs.
- About 6 GB of free disk space.
- A Google account, for Antigravity.
- About 25 minutes for setup. Most of it is a 2.4 GB model download.

## Set up

1. Clone this repository, or download it as a ZIP and unzip it.
2. Run the setup script. It installs the packages and the model and checks the result.
   - **Windows:** open the `starter-project` folder and double-click `get_ready.bat`.
   - **Mac:** in a terminal, in the folder above this one, run `python3 starter-project/get_ready.py`.

   When it finishes, every line of the summary says `OK`. If one says `MISSING`, fix what the messages say and run it again. It skips what is already done.
3. Install Antigravity, sign in, and create a project on the `starter-project` folder.
4. Ask the agent: "Read AGENTS.md and tell me the three most important rules you must follow." If it answers with rules about building one phase at a time, you are ready.

Full details and fixes: [specs/00-setup.md](specs/00-setup.md).

## Build it

Build four phases in order. Each phase has a spec. Open the spec, read the top, then follow the same loop.

| Phase | You build | Spec |
| --- | --- | --- |
| 1 | The river data, and clues a model can learn from | [01-sense-and-clues.md](specs/01-sense-and-clues.md) |
| 2 | A free guess to beat, and a tiny neural network | [02-rival-and-forecaster.md](specs/02-rival-and-forecaster.md) |
| 3 | Four tools, and an agent that calls them | [03-tools-and-agent.md](specs/03-tools-and-agent.md) |
| 4 | A page that shows the chat and every tool call | [04-page.md](specs/04-page.md) |

For every phase:

1. **Predict.** Answer the questions at the top of the spec on paper before you run anything.
2. **Plan.** Give the agent this prompt, with the phase changed. Read its plan and approve it only when you understand it.

   ```
   Read AGENTS.md and SPEC.md. Plan phase 2 from specs/02-rival-and-forecaster.md. Wait for my approval before you write code.
   ```
3. **Build and check.** The agent builds one part. Run the checks under "Done when". Move to the next part only when the numbers match.
4. **Explain.** Answer the Explain questions in your own words first, then check with the agent. Try the small change.

Three rules:

- Read every terminal command before you approve it.
- Keep no code you cannot explain in one sentence.
- A wrong guess teaches more than an answer you were handed.

[SPEC.md](SPEC.md) describes the finished app and what must match. [AGENTS.md](AGENTS.md) holds the rules your agent follows.

## If you get stuck

1. Read "Done when" again. Is the number you see close to the number it expects?
2. Ask the agent: "Explain why this fails. Do not fix it yet."
3. Tell the agent "catch up phase 2", or "catch up phase 2 part A". It copies that finished part from the reference app in the folder above and connects it to your code. Read the copied code afterwards. If the agent cannot read the folder above, copy the files yourself.

| Part | Reference files, one folder up |
| --- | --- |
| 1 Sense | `watch/config.py`, `watch/usgs.py`, `watch/parse.py`, `watch/clean.py` |
| 1 Clues | `watch/clues.py` |
| 2 Rival | `watch/rival.py` |
| 2 Forecaster | `watch/forecaster.py`, `watch/river.py` |
| 3 Tools | `watch/tools.py` |
| 3 Agent | `watch/agent.py`, `watch/models.py`, `watch/local_server.py` |
| 4 Page | `watch/server.py`, `watch/status.py`, the `web` folder |

An error message is not a failure. It is the computer telling you where to look.

When you finish, run `python3 start.py` in the folder above (`py start.py` on Windows) and put the finished app next to yours. What did you do differently?
