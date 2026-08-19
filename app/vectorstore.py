from langchain_chroma import Chroma

from app.config import CHROMA_PATH, COLLECTION_NAME
from app.embeddings import get_embeddings


def get_vectorstore():
    embeddings = get_embeddings()

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embeddings,
        persist_directory=CHROMA_PATH
    )


def build_vectorstore(documents):
    embeddings = get_embeddings()

    vectorstore = Chroma.from_documents(
        documents=documents,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_PATH
    )

    return vectorstore