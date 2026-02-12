from fastapi import FastAPI
from app.api import ingest,chat
from fastapi.middleware.cors import CORSMiddleware
from app.api.chat import router as chat_router
from pydantic import BaseModel
from typing import List

app = FastAPI(title="RAG Backend")

app.include_router(ingest.router, prefix="/api")
app.include_router(chat.router, prefix="/api")
app.include_router(chat_router, prefix="/api")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials= True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return{"status": "RAG backend running"}

class ChatRequest(BaseModel):
    question: str
    
class ChatResponse(BaseModel):
    answer: str
    citations: List[str]

@app.post("/api/chat", response_model=ChatResponse)
async def chat(req: ChatResponse):

    #Exmaple dummy data (replace with your RAG logic)
    answer = "This is your generated answer."
    citations = [
        "Page 1 - OSI Model",
        "Page 3 - TCP/IP History"
    ]

    return {
        "answer": answer,
        "citations": citations
    }