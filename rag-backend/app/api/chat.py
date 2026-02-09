from fastapi import APIRouter
from pydantic import BaseModel
from app.rag.chain import build_rag_chain

router = APIRouter()

class ChatRequest(BaseModel):
    question: str

@router.post("/chat")
async def chat(req: ChatRequest):
    chain = build_rag_chain()
    # for chunk in chain.stream(question):
    #     print(chunk, end="", flush=True)
    answer = chain.invoke(req.question)
    return {"answer": answer}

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