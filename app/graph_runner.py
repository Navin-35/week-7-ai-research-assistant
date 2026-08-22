from langchain_core.messages import HumanMessage

from app.graph import build_graph


def run_research_agent(query: str):

    graph = build_graph()

    initial_state = {
        "messages": [
            HumanMessage(
                content=query
            )
        ]
    }

    result = graph.invoke(
        initial_state
    )

    return result