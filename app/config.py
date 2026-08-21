import os
from dotenv import load_dotenv

load_dotenv()

PROJECT_NAME = os.getenv(
    "PROJECT_NAME",
    "AI Research Assistant"
)

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2"
)

CHROMA_PATH = os.getenv(
    "CHROMA_PATH",
    "./chroma_db"
)

COLLECTION_NAME = os.getenv(
    "COLLECTION_NAME",
    "research_documents"
)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")