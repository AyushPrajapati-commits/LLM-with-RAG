# LLM RAG Application (Local)

A full-stack Retrieval-Augmented Generation (RAG) system built using:

- FastAPI (backend)
- LangChain + FAISS
- HuggingFace embeddings
- Ollama (local LLM)
- Next.js (frontend)

## Architecture
- Documents → Embeddings → FAISS
- Query → Retriever → LLM → Answer

## Setup

### Backend
```bash
cd rag-backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
