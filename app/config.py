import os

from dotenv import load_dotenv


load_dotenv()


GOOGLE_API_KEY = os.getenv(
    "GOOGLE_API_KEY"
)

CHROMA_PATH = os.getenv(
    "CHROMA_PATH",
    "chroma_db"
)

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "research_documents"
)

DOCUMENTS_PATH = os.getenv(
    "DOCUMENTS_PATH",
    "data/documents"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)


if not GOOGLE_API_KEY:
    raise ValueError(
        "GOOGLE_API_KEY is not set in the .env file."
    )