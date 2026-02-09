from langchain_community.document_loaders import PyPDFLoader, TextLoader

def load_document(path: str):
    if path.endswith(".pdf"):
        loader = PyPDFLoader(path)
    else:
        loader = TextLoader(path, encoding="utf-8")
    
    return loader.load()