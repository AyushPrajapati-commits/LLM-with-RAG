from app.rag.vectorstore import load_vectorstore

def get_retriever():
    db=load_vectorstore()
    if db is None:
        raise RuntimeError("Vector store not initialized")
    return db.as_retriever(search_kwargs={"k":4})