from app.graph_runner import run_research_agent


def main():

    query = (
        "What is Retrieval-Augmented Generation "
        "and why is it useful for AI applications?"
    )

    print("=" * 70)
    print("AI RESEARCH ASSISTANT - LANGGRAPH")
    print("=" * 70)

    print("\nUser:")
    print(query)

    result = run_research_agent(query)

    final_message = result["messages"][-1]

    print("\nAssistant:")
    print(final_message.content)


if __name__ == "__main__":
    main()