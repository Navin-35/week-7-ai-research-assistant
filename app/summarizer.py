from langchain_google_genai import (
    ChatGoogleGenerativeAI
)

from app.config import GOOGLE_API_KEY


def create_summarizer():

    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )


def summarize_research(
    query: str,
    research_context: str
) -> str:

    llm = create_summarizer()

    prompt = f"""
You are an AI Research Assistant.

Answer the user's question using the
retrieved research information.

USER QUESTION:
{query}

RESEARCH INFORMATION:
{research_context}

Instructions:

1. Give a clear and accurate answer.
2. Use only the retrieved information when
   discussing research-specific facts.
3. Do not invent unsupported information.
4. Combine information from multiple results
   when useful.
5. Keep the answer concise but informative.
6. Use simple headings or bullet points when
   they improve readability.
7. Mention sources when appropriate.
"""

    response = llm.invoke(
        prompt
    )

    return response.content