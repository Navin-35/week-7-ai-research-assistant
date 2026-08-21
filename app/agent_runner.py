from langchain_core.messages import HumanMessage, ToolMessage

from app.agent import create_agent
from app.tools import research_search , calculate


def run_agent(user_query: str):
    agent = create_agent()

    tools = {
    "research_search": research_search,
    "calculate": calculate
    }

    messages = [
        HumanMessage(content=user_query)
    ]

    while True:
        response = agent.invoke(messages)

        messages.append(response)

        if not response.tool_calls:
            return response.content

        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            tool_id = tool_call["id"]

            tool = tools.get(tool_name)

            if tool is None:
                tool_result = "Tool not found."

            else:
                tool_result = tool.invoke(tool_args)

            messages.append(
                ToolMessage(
                    content=str(tool_result),
                    tool_call_id=tool_id
                )
            )