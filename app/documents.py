from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


DATA_DIR = Path("data/documents")


TOPIC_MAP = {
    "rag.txt": "RAG",
    "ai_agents.txt": "Agents",
    "machine_learning.txt": "Machine Learning",
    "langchain.txt": "LangChain",
    "langgraph.txt": "LangGraph",
    "vector_databases.txt": "Vector Databases",
}


def load_documents():
    documents = []

    for file_path in DATA_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        metadata = {
            "source": file_path.name,
            "file_type": "txt",
            "topic": TOPIC_MAP.get(
                file_path.name,
                "Unknown"
            ),
        }

        documents.append(
            Document(
                page_content=text,
                metadata=metadata
            )
        )

    return documents


def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    return splitter.split_documents(documents)