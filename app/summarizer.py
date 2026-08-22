from langchain_google_genai import ChatGoogleGenerativeAI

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
You are an AI research assistant.

Answer the user's research question using
only the retrieved research information below.

User question:
{query}

Retrieved research information:
{research_context}

Instructions:
- Give a clear and concise answer.
- Combine information from multiple sources when useful.
- Do not invent unsupported facts.
- Mention important source names when appropriate.
- Avoid unnecessary repetition.
- If the retrieved information is insufficient,
  clearly say so.

Write a well-structured research summary.
"""

    response = llm.invoke(prompt)

    return response.content