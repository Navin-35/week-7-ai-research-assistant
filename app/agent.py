from langchain_google_genai import ChatGoogleGenerativeAI

from app.config import GOOGLE_API_KEY
from app.tools import research_search, calculate


def create_agent():
    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )

    tools = [
        research_search,
        calculate
    ]

    llm_with_tools = llm.bind_tools(tools)

    return llm_with_tools