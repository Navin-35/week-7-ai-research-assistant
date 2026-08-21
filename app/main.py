from app.agent_runner import run_agent


def main():
    query = (
        "What is Retrieval-Augmented Generation, "
        "and why is it useful for AI applications?"
    )

    print("=" * 70)
    print("AI RESEARCH ASSISTANT")
    print("=" * 70)

    print("\nUser:")
    print(query)

    answer = run_agent(query)

    print("\nAssistant:")
    print(answer)


if __name__ == "__main__":
    main()