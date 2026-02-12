from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from app.rag.vectorstore import save_vectorstore

def ingest_file(file_path):

    loader = PyPDFLoader(file_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap=200,
    )

    split_docs = splitter.split_documents(docs)

    save_vectorstore(split_docs)