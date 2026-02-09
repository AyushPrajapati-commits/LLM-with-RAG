from fastapi import APIRouter, UploadFile, File
from app.utils.file_handler import save_file
from app.rag.loader import load_document
from app.rag.splitter import split_documents
from app.rag.vectorstore import save_vectorstore

router = APIRouter(tags=["Ingestion"])

# @router.get("/ingest/health")
# async def ingest_document(file: UploadFile = File(...)):
#     path = save_file(file)
#     return {
#             "status": "uploaded",
#             "file_path": path
#             }

@router.post("/ingest")
async def ingest_document(file: UploadFile = File(...)):
    path = save_file(file)

    docs = load_document(path)
    chunks = split_documents(docs)

    save_vectorstore(chunks)

    vs=save_vectorstore(chunks)
    results = vs.similarity_search("test", k=1)
    print(results[0].page_content)

    return {
        "status": "indexed",
        "documents": len(docs),
        "chunks": len(chunks),
    }

