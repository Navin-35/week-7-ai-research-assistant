from app.graph_runner import (
    run_research_agent
)


def main():

    thread_id = "research-session-1"

    print()
    print("=" * 70)
    print("        AI RESEARCH ASSISTANT")
    print("=" * 70)
    print()
    print(
        "Ask research questions using your knowledge base."
    )
    print(
        "Type 'exit' to stop."
    )
    print()

    while True:

        query = input(
            "You: "
        ).strip()

        if not query:
            continue

        if query.lower() == "exit":
            print(
                "\nGoodbye!"
            )
            break

        try:

            result = run_research_agent(
                query=query,
                thread_id=thread_id
            )

            summary = result.get(
                "summary"
            )

            if summary:

                print(
                    "\nAssistant:"
                )

                print(
                    summary
                )

            else:

                messages = (
                    result.get(
                        "messages",
                        []
                    )
                )

                if messages:

                    print(
                        "\nAssistant:"
                    )

                    print(
                        messages[-1].content
                    )

        except Exception as e:

            print(
                f"\nError: {e}"
            )

        print()


if __name__ == "__main__":
    main()