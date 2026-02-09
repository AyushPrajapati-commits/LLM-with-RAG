import os
from langchain_community.vectorstores import FAISS
from app.rag.embeddings import get_embeddings

VECTOR_DB_PATH = "storage/faiss_index"

def save_vectorstore(docs):
    embeddings = get_embeddings()
    db = FAISS.from_documents(docs, embeddings)
    db.save_local(VECTOR_DB_PATH)
    return db

def load_vectorstore():
    if not os.path.exists(VECTOR_DB_PATH):
        return None
    embeddings = get_embeddings()
    return FAISS.load_local(VECTOR_DB_PATH, embeddings, allow_dangerous_deserialization=True)