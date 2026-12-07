import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from watch import agent, local_server, models
from watch.config import PAGE_PORT, WEB_FOLDER
from watch.status import build_status

load_dotenv()
app = FastAPI()


class Question(BaseModel):
    question: str
    model: str


@app.get("/api/status")
def status():
    return build_status()


@app.get("/api/models")
def list_models():
    return {"models": models.list_models()}


@app.post("/api/ask")
async def ask(body: Question):
    try:
        return await agent.ask(body.question, body.model)
    except Exception as error:
        failure = {"text": f"The model could not answer: {error}", "calls": []}
        return JSONResponse(failure, status_code=502)


app.mount("/", StaticFiles(directory=WEB_FOLDER, html=True), name="web")


def main():
    local_server.ensure_running()
    uvicorn.run(app, host="127.0.0.1", port=PAGE_PORT)


if __name__ == "__main__":
    main()
