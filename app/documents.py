from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


DATA_DIR = Path("data/documents")
def load_documents():
    documents = []

    metadata_map = {
        "rag.txt": {
            "topic": "RAG",
            "year": 2026
        },
        "ai_agents.txt": {
            "topic": "Agents",
            "year": 2026
        },
        "machine_learning.txt": {
            "topic": "Machine Learning",
            "year": 2026
        }
    }

    for file_path in DATA_DIR.glob("*.txt"):
        text = file_path.read_text(encoding="utf-8")

        metadata = {
            "source": file_path.name,
            "file_type": "txt",
            **metadata_map.get(file_path.name, {})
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