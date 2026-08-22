from langchain_core.tools import tool


@tool
def research_search(query: str) -> str:
    """
    Search the research knowledge base for information
    relevant to the user's query.
    """

    print(
        f"\n[TOOL] research_search: {query}"
    )

    from app.retrieval import create_index
    from app.retrieval_strategies import multi_document_search

    try:

        vectorstore = create_index()

        results = multi_document_search(
            vectorstore=vectorstore,
            queries=[query],
            k=3
        )

        if not results:
            return (
                "No relevant information was found."
            )

        formatted_results = []

        for i, document in enumerate(
            results,
            start=1
        ):

            source = document.metadata.get(
                "source",
                "Unknown"
            )

            topic = document.metadata.get(
                "topic",
                "Unknown"
            )

            content = (
                document.page_content.strip()
            )

            formatted_results.append(
                f"""
RESULT {i}
SOURCE: {source}
TOPIC: {topic}

{content}
"""
            )

        return "\n".join(
            formatted_results
        )

    except Exception as e:

        return (
            f"Research search failed: {str(e)}"
        )


@tool
def calculate(expression: str) -> str:
    """
    Calculate a mathematical expression.
    """

    print(
        f"\n[TOOL] calculate: {expression}"
    )

    try:

        allowed_characters = set(
            "0123456789+-*/().% "
        )

        if not all(
            char in allowed_characters
            for char in expression
        ):
            return (
                "Invalid mathematical expression."
            )

        result = eval(
            expression,
            {
                "__builtins__": {}
            }
        )

        return str(result)

    except Exception as e:

        return (
            f"Calculation failed: {str(e)}"
        )