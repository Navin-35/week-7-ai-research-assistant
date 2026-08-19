from app.retrieval import create_index, search


def print_results(title, results):
    print(f"\n{'=' * 60}")
    print(title)
    print(f"{'=' * 60}")

    for i, doc in enumerate(results, start=1):
        print(f"\nResult {i}")
        print(f"Source: {doc.metadata.get('source')}")
        print(f"Type: {doc.metadata.get('file_type')}")
        print(f"Content: {doc.page_content[:300]}...")


def main():
    vectorstore = create_index()

    query = "How does retrieval augmented generation work?"

    results = search(
        vectorstore,
        query,
        k=3
    )

    print_results(
        "SIMILARITY SEARCH",
        results
    )
    filtered_results = search(
    vectorstore,
    "How does retrieval work?",
    k=3,
    metadata_filter={
        "topic": "RAG"
    }
    )   

    print_results(
        "METADATA FILTERED SEARCH",
        filtered_results
    )


if __name__ == "__main__":
    main()