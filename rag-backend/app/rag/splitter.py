from langchain_text_splitters import RecursiveCharacterTextSplitter
from typing import List
# from langchain.schema import Document

def split_documents(docs: List):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 500,
        chunk_overlap = 100,
        separators=["/n/n", "/n", " ", ""]
    )

    return splitter.split_documents(docs)