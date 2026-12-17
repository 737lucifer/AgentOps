from langchain_groq import ChatGroq

from app.core.config import get_settings


def get_llm():

    settings = get_settings()

    return ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=settings.llm_api_key,
        temperature=0,
        timeout=settings.llm_timeout_seconds
    )