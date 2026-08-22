# AI Research Assistant

A Retrieval-Augmented Generation (RAG) research assistant built with LangChain, LangGraph, Google Gemini, and ChromaDB. It answers questions from a local knowledge base using vector search, an AI agent with tool calling, and conversational memory.

## Features

- **Advanced RAG** — query rewriting, multi-query and multi-document retrieval
- **AI Agent** — decides when to search research documents vs. perform calculations
- **Custom Tools** — `research_search` and `calculate`
- **LangGraph Workflow** — graph-based orchestration with conditional routing
- **Conversation Memory** — thread-based memory via `MemorySaver`
- **Summarization** — concise, source-grounded final answers

## Architecture

```
User Query → Query Rewriter → Retriever (ChromaDB) → Agent
                                                          │
                                          ┌───────────────┴───────────────┐
                                          ▼                               ▼
                                   Research Search                   Calculator
                                          │
                                          ▼
                                 Research Processing → Summarizer → Final Response
```

## Tech Stack

| Technology    | Purpose                          |
|---------------|-----------------------------------|
| Python        | Core language                    |
| LangChain     | LLM & RAG framework              |
| LangGraph     | Agent workflow orchestration     |
| Google Gemini | Language model                   |
| ChromaDB      | Vector database                  |

## Project Structure

```
week-7-ai-research-assistant/
├── app/
│   ├── config.py, documents.py, embeddings.py
│   ├── vectorstore.py, retrieval.py, query_rewriter.py
│   ├── tools.py, agent.py, state.py, graph.py
│   ├── summarizer.py, main.py
├── data/documents/
├── chroma_db/
├── requirements.txt
└── .env.example
```

## Setup

```bash
# Clone and enter the project
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd week-7-ai-research-assistant

# Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1   # Windows PowerShell

# Install dependencies
pip install -r requirements.txt
```

Create a `.env` file:

```env
GOOGLE_API_KEY=your_google_api_key_here
CHROMA_PATH=chroma_db
COLLECTION_NAME=research_documents
DOCUMENTS_PATH=data/documents
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

## Usage

```bash
python -m app.main
```

Example queries:

```
You: What is RAG?
You: Why is it useful?
You: What is the difference between LangChain and LangGraph?
You: Calculate 25 * 16
```

## Roadmap

- Web search integration
- Persistent database-backed memory
- Source citations & PDF export
- Streamlit / React interface
- Multi-agent research workflows

## Author

**Navin Kumar**
CSE Student, IIIT Bhagalpur