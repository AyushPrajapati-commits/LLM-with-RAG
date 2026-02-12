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

    #Remove Duplicates
    unique_sources = {}
    for i, doc in enumerate(result["docs"]):
        source_name = doc.metadata.get("source", "unknown").split("\\")[-1]
        if source_name not in unique_sources:
            unique_sources[source_name] = len(unique_sources) + 1
    
    #Clean Answer (removing inline [Source: ...])
    clean_answer = result["answer"]
    import re
    clean_answer = re.sub(r"\[Source: . *?\]", "", clean_answer)

    return {
        "answer": clean_answer.strip(),
        "sources": [
            {"id": id, "source": source}
            for source, id in unique_sources.items()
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