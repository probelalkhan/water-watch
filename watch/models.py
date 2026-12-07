import os

from google.adk.models.lite_llm import LiteLlm

from watch import local_server
from watch.config import CLOUD_MODEL, LOCAL_SERVER_URL


def cloud_key_is_set():
    return bool(os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY"))


def list_models():
    cloud = [CLOUD_MODEL] if cloud_key_is_set() else []
    return local_server.list_model_ids() + cloud


def is_cloud(name):
    return name.startswith("gemini")


def build_model(name):
    if is_cloud(name):
        return name
    return LiteLlm(model="openai/" + name, api_base=LOCAL_SERVER_URL, api_key="local")
