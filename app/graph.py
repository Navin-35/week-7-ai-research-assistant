from langgraph.graph import StateGraph, START, END
from langgraph.prebuilt import ToolNode

from app.state import AgentState
from app.agent import create_agent
from app.tools import research_search, calculate


tools = [
    research_search,
    calculate
]

llm_with_tools = create_agent()


def agent_node(state: AgentState):

    print("\n[AGENT NODE]")

    response = llm_with_tools.invoke(
        state["messages"]
    )

    if response.tool_calls:
        print(
            "[AGENT] Tool requested:",
            response.tool_calls
        )
    else:
        print(
            "[AGENT] No tool required"
        )

    return {
        "messages": [response]
    }

tool_node = ToolNode(tools)


def should_continue(state: AgentState):
    last_message = state["messages"][-1]

    if getattr(last_message, "tool_calls", None):
        return "tools"

    return END


def build_graph():

    graph = StateGraph(AgentState)

    graph.add_node(
        "agent",
        agent_node
    )

    graph.add_node(
        "tools",
        tool_node
    )

    graph.add_edge(
        START,
        "agent"
    )

    graph.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "tools",
            END: END
        }
    )

    graph.add_edge(
        "tools",
        "agent"
    )

    return graph.compile()