from app.documents import load_documents, split_documents
from app.vectorstore import build_vectorstore


def create_index():
    documents = load_documents()
    chunks = split_documents(documents)

    print(f"Loaded documents: {len(documents)}")
    print(f"Created chunks: {len(chunks)}")

    return build_vectorstore(chunks)