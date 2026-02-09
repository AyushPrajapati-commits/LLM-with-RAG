from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama as OllamaLLM
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableParallel
from app.rag.retriever import get_retriever
import os
# import logging

USE_OLLAMA = os.getenv("USE_OLLAMA", "false").lower() == "true"

if USE_OLLAMA:
    llm = OllamaLLM(model = "mistral", temperature = 0.2, num_ctx= 2048,)
else:
    from langchain_openai import ChatOpenAI
    llm = ChatOpenAI(model= "gpt-4o-mini")



def build_rag_chain():
    retriever =  get_retriever()

    llm = OllamaLLM(
        model = "mistral:7b-instruct-q4_K_M",
        temperature = 0.2,
        num_ctx = 2048,
    )

    template = """
    You are a precise assistant.
    
    Answer ONLY using the provide context.
    If the answer is not in the context, say:
    "I don't have enough information to answer that".

    Context:
    {context}

    Question:
    {question}
    
    Answer
    """

    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )

    def format_docs(docs):
        return "\n\n".join(doc.page_content for doc in docs)

    chain = RunnableParallel(
        {
            "docs": retriever,
            "question": RunnablePassthrough(),
        }
        ) | RunnableLambda(
            lambda x: {
                "context": "\n\n".join(d.page_content for d in x["docs"]),
                "question": x["question"],
                "sources": [d.metadata for d in x["docs"]],
            }
        ) | prompt | llm | StrOutputParser()
    # logging.basicConfig(level=logging.INFO)
    # docs = retriever.invoke(question)
    # logging.info(f"Retrieved {len(docs)} docs")

    return chain
