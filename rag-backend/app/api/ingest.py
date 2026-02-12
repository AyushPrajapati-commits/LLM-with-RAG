from fastapi import APIRouter, UploadFile, File
from app.utils.file_handler import save_file
from app.rag.loader import load_document
from app.rag.splitter import split_documents
from app.rag.vectorstore import save_vectorstore
import shutil
import os
from app.rag.ingest import ingest_file

router = APIRouter(tags=["Ingestion"])
UPLOAD_DIR = "data/raw_docs"
os.makedirs(UPLOAD_DIR, exist_ok=True)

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

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    #Saving file locally
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    #Send file to RAG ingestion
    ingest_file(file_path)

    return{"message": f"{file.filename} uploaded and indexed successfullt"}
