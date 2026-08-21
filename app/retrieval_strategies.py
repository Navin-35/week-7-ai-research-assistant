from typing import Optional

from langchain_core.documents import Document


def similarity_search(
    vectorstore,
    query: str,
    k: int = 4,
    metadata_filter: Optional[dict] = None
):
    if metadata_filter:
        return vectorstore.similarity_search(
            query,
            k=k,
            filter=metadata_filter
        )

    return vectorstore.similarity_search(
        query,
        k=k
    )


def mmr_search(
    vectorstore,
    query: str,
    k: int = 4,
    fetch_k: int = 10,
    metadata_filter: Optional[dict] = None
):
    if metadata_filter:
        return vectorstore.max_marginal_relevance_search(
            query,
            k=k,
            fetch_k=fetch_k,
            filter=metadata_filter
        )

    return vectorstore.max_marginal_relevance_search(
        query,
        k=k,
        fetch_k=fetch_k
    )


def deduplicate_documents(
    documents: list[Document]
):
    unique_documents = []
    seen = set()

    for document in documents:
        key = (
            document.metadata.get("source"),
            document.page_content
        )

        if key not in seen:
            seen.add(key)
            unique_documents.append(document)

    return unique_documents


def multi_document_search(
    vectorstore,
    queries: list[str],
    k: int = 3,
    metadata_filter: Optional[dict] = None
):
    all_documents = []

    for query in queries:
        results = mmr_search(
            vectorstore=vectorstore,
            query=query,
            k=k,
            fetch_k=k * 3,
            metadata_filter=metadata_filter
        )

        all_documents.extend(results)

    return deduplicate_documents(all_documents)
def compare_strategies(
    vectorstore,
    query: str
):
    similarity_results = similarity_search(
        vectorstore,
        query,
        k=4
    )

    mmr_results = mmr_search(
        vectorstore,
        query,
        k=4,
        fetch_k=10
    )

    return {
        "similarity": similarity_results,
        "mmr": mmr_results
    }