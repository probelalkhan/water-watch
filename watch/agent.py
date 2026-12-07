from google.adk.agents import Agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

from watch.models import build_model
from watch.tools import TOOLS

APP_NAME = "water_watch"
USER_ID = "student"

INSTRUCTION = (
    "You answer questions about one river, using the tools you are given. "
    "Always call a tool before giving any number. Never invent a reading. "
    "Give the typical miss with every forecast. "
    "Say a forecast is a guess, not a promise. "
    "If asked about anything else, say you only know this river. "
    "Quote the numbers from the tool exactly. "
    "For questions about worry or risk, call forecast_next_week and then check_alert with level 8.0, without asking the user for a level. "
    "For questions about how good the forecast is, call scoreboard and give both numbers. "
    "Keep answers to two or three sentences."
)


def describe_call(call):
    arguments = ", ".join(f"{key}={value}" for key, value in call.args.items())
    return f"{call.name}({arguments})"


def describe_result(response):
    return str(response.response["result"])


def answer_text(event):
    return "".join(part.text or "" for part in event.content.parts)


async def ask(question, model_name):
    agent = Agent(name=APP_NAME, model=build_model(model_name), instruction=INSTRUCTION, tools=TOOLS)
    sessions = InMemorySessionService()
    runner = Runner(agent=agent, app_name=APP_NAME, session_service=sessions)
    session = await sessions.create_session(app_name=APP_NAME, user_id=USER_ID)
    message = types.Content(role="user", parts=[types.Part(text=question)])
    calls, results, text = [], [], ""
    async for event in runner.run_async(user_id=USER_ID, session_id=session.id, new_message=message):
        calls += [describe_call(call) for call in event.get_function_calls()]
        results += [describe_result(response) for response in event.get_function_responses()]
        if event.is_final_response():
            text = answer_text(event)
    return {"text": text, "calls": list(zip(calls, results))}
