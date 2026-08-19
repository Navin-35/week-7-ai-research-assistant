from app.documents import load_documents, split_documents
from app.vectorstore import build_vectorstore


def create_index():
    documents = load_documents()
    chunks = split_documents(documents)

    print(f"Loaded documents: {len(documents)}")
    print(f"Created chunks: {len(chunks)}")

    vectorstore = build_vectorstore(chunks)

    return vectorstore


def search(vectorstore, query, k=4, metadata_filter=None):
    if metadata_filter:
        results = vectorstore.similarity_search(
            query,
            k=k,
            filter=metadata_filter
        )
    else:
        results = vectorstore.similarity_search(
            query,
            k=k
        )

    return results