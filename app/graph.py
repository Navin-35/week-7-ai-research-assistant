from langgraph.graph import (
    StateGraph,
    START,
    END
)

from langgraph.prebuilt import ToolNode

from langgraph.checkpoint.memory import (
    MemorySaver
)

from app.state import AgentState

from app.agent import create_agent

from app.tools import (
    research_search,
    calculate
)

from app.summarizer import (
    summarize_research
)


tools = [
    research_search,
    calculate
]


llm_with_tools = create_agent()


def agent_node(
    state: AgentState
):

    print(
        "\n[AGENT NODE]"
    )

    response = llm_with_tools.invoke(
        state["messages"]
    )

    if response.tool_calls:

        print(
            "[AGENT] Tool requested:"
        )

        print(
            response.tool_calls
        )

    else:

        print(
            "[AGENT] No tool required"
        )

    return {
        "messages": [
            response
        ]
    }


tool_node = ToolNode(
    tools
)


def collect_research(
    state: AgentState
):

    print(
        "\n[RESEARCH PROCESSING NODE]"
    )

    research_results = []

    for message in state["messages"]:

        if message.type == "tool":

            research_results.append(
                message.content
            )

    research_context = (
        "\n\n".join(
            research_results
        )
    )

    return {
        "research_context":
            research_context
    }


def summarize_node(
    state: AgentState
):

    print(
        "\n[SUMMARIZER NODE]"
    )

    user_query = ""

    for message in state["messages"]:

        if message.type == "human":

            user_query = (
                message.content
            )

            break

    research_context = (
        state.get(
            "research_context",
            ""
        )
    )

    if not research_context:

        return {
            "summary":
                "No research information was found."
        }

    summary = summarize_research(
        query=user_query,
        research_context=research_context
    )

    return {
        "summary": summary
    }


def should_continue(
    state: AgentState
):

    last_message = (
        state["messages"][-1]
    )

    if getattr(
        last_message,
        "tool_calls",
        None
    ):

        return "tools"

    if state.get(
        "research_context"
    ):

        return "summarize"

    return END


def build_graph():

    graph = StateGraph(
        AgentState
    )

    graph.add_node(
        "agent",
        agent_node
    )

    graph.add_node(
        "tools",
        tool_node
    )

    graph.add_node(
        "collect_research",
        collect_research
    )

    graph.add_node(
        "summarize",
        summarize_node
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
            "summarize": "summarize",
            END: END
        }
    )

    graph.add_edge(
        "tools",
        "collect_research"
    )

    graph.add_edge(
        "collect_research",
        "agent"
    )

    graph.add_edge(
        "summarize",
        END
    )

    memory = MemorySaver()

    return graph.compile(
        checkpointer=memory
    )