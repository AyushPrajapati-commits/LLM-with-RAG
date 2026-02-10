from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.chain import build_rag_chain

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

chain = build_rag_chain()

@router.post("/chat")
async def chat(req: ChatRequest):
    print("Chain type: ", type(chain))
    result = chain.invoke(req.question)
    return {
        "answer": result["answer"],
        "sources": [
            {
                "id": i + 1,
                "content": doc.page_content,
                "source": doc.metadata.get("source", "unknown")
            }
            for i,doc in enumerate(result["docs"])
        ]
        }

@router.get("/health")
def health():
    return{"status": "ok"}

@router.get("/stats")
def stats():
    return{
        "model": "mistral",
        "llm_runtime": "ollama",
        "vector_store": "faiss",
        "embedding": "huggingface",
    }