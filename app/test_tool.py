from app.tools import research_search


def main():
    result = research_search.invoke(
        "What is Retrieval-Augmented Generation?"
    )

    print("\n")
    print("=" * 70)
    print("RESEARCH SEARCH TOOL")
    print("=" * 70)
    print(result)


if __name__ == "__main__":
    main()