from langchain_core.tools import tool
@tool
def research_search(query: str) -> str:

    print(
        f"\n[TOOL] research_search called with: {query}"
    )

    ...
@tool
def calculate(expression: str) -> str:

    print(
        f"\n[TOOL] calculate called with: {expression}"
    )

    ...
    
@tool
def research_search(query: str) -> str:
    """
    Search the research knowledge base for information
    relevant to the user's query.
    """

    from app.retrieval import create_index
    from app.retrieval_strategies import multi_document_search

    vectorstore = create_index()

    queries = [query]

    results = multi_document_search(
        vectorstore=vectorstore,
        queries=queries,
        k=3
    )

    if not results:
        return "No relevant information was found."

    formatted_results = []

    for i, document in enumerate(results, start=1):
        source = document.metadata.get(
            "source",
            "Unknown"
        )

        topic = document.metadata.get(
            "topic",
            "Unknown"
        )

        content = document.page_content

        formatted_results.append(
            f"""
Result {i}
Source: {source}
Topic: {topic}
Content: {content}
"""
        )

    return "\n".join(formatted_results)

@tool
def calculate(expression: str) -> str:
    """
    Evaluate a basic mathematical expression.
    Use this tool when the user asks for a calculation.
    """

    try:
        allowed_characters = set(
            "0123456789+-*/(). "
        )

        if not set(expression) <= allowed_characters:
            return "Invalid mathematical expression."

        result = eval(
            expression,
            {
                "__builtins__": {}
            },
            {}
        )

        return str(result)

    except Exception:
        return "Could not calculate the expression."