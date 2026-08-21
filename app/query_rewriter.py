from langchain_google_genai import ChatGoogleGenerativeAI
from app.config import GOOGLE_API_KEY


def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        google_api_key=GOOGLE_API_KEY,
        temperature=0
    )


def rewrite_query(query: str, number_of_queries: int = 3):
    llm = get_llm()

    prompt = f"""
You are a search query optimization assistant.

Rewrite the user's question into {number_of_queries}
different search queries that can retrieve relevant
information from a knowledge base.

The queries should:
- preserve the original meaning
- use different wording
- focus on important concepts
- be suitable for semantic vector search

Return ONLY the queries.
Return one query per line.

User question:
{query}
"""

    response = llm.invoke(prompt)

    queries = [
        line.strip()
        for line in response.content.split("\n")
        if line.strip()
    ]

    return queries[:number_of_queries]