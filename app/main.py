from app.graph_runner import (
    run_research_agent
)


def main():

    thread_id = "research-session-1"

    print("=" * 70)
    print("AI RESEARCH ASSISTANT")
    print("=" * 70)

    query_1 = (
        "What is Retrieval-Augmented Generation?"
    )

    print("\nUser:")
    print(query_1)

    result_1 = run_research_agent(
        query_1,
        thread_id
    )

    print("\nAssistant:")
    print(
        result_1.get(
            "summary",
            "No summary generated."
        )
    )

    query_2 = (
        "Why is it useful?"
    )

    print("\nUser:")
    print(query_2)

    result_2 = run_research_agent(
        query_2,
        thread_id
    )

    print("\nAssistant:")
    print(
        result_2.get(
            "summary",
            "No summary generated."
        )
    )


if __name__ == "__main__":
    main()  