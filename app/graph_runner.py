from langchain_core.messages import (
    HumanMessage
)

from app.graph import build_graph


graph = build_graph()


def run_research_agent(
    query: str,
    thread_id: str
):

    initial_state = {
        "messages": [
            HumanMessage(
                content=query
            )
        ],
        "research_context": "",
        "summary": ""
    }

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    result = graph.invoke(
        initial_state,
        config=config
    )

    return result