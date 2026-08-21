from app.retrieval import create_index
from app.query_rewriter import rewrite_query
from app.retrieval_strategies import (
    similarity_search,
    mmr_search,
    multi_document_search,
    compare_strategies
)


def print_results(title, results):
    print(f"\n{'=' * 70}")
    print(title)
    print(f"{'=' * 70}")

    if not results:
        print("No results found.")
        return

    for i, document in enumerate(results, start=1):
        print(f"\nResult {i}")
        print(f"Source: {document.metadata.get('source')}")
        print(f"Topic: {document.metadata.get('topic')}")
        print(f"Content: {document.page_content[:350]}...")


def main():
    vectorstore = create_index()

    user_query = (
        "How are AI agents and RAG related "
        "in modern AI applications?"
    )

    print("\nOriginal Query:")
    print(user_query)

    rewritten_queries = rewrite_query(
        user_query,
        number_of_queries=3
    )

    print("\nRewritten Queries:")

    for i, query in enumerate(
        rewritten_queries,
        start=1
    ):
        print(f"{i}. {query}")

    similarity_results = similarity_search(
        vectorstore,
        rewritten_queries[0],
        k=4
    )

    print_results(
        "SIMILARITY SEARCH",
        similarity_results
    )

    mmr_results = mmr_search(
        vectorstore,
        rewritten_queries[0],
        k=4,
        fetch_k=10
    )

    print_results(
        "MMR SEARCH",
        mmr_results
    )

    multi_results = multi_document_search(
        vectorstore,
        rewritten_queries,
        k=2
    )

    print_results(
        "MULTI-DOCUMENT MULTI-QUERY SEARCH",
        multi_results
    )


if __name__ == "__main__":
    main()