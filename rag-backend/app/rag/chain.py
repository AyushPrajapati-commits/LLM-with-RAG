from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama as OllamaLLM
from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableParallel
from app.rag.retriever import get_retriever
import os

USE_OLLAMA = os.getenv("USE_OLLAMA", "false").lower() == "true"

def build_rag_chain():
    retriever =  get_retriever()

    llm = OllamaLLM(
        model = "mistral",
        temperature = 0.2,
        num_ctx = 2048,
    )

    template = """
    You are a precise assistant.

    Answer ONLY using the provided context.
    If the answer is not in the context, say:
    "You don't know".

    IMPORTANT RULES:
    - Every sentence MUST end with a citation like:
    [Source: filename]
    - Use ONLY the sources provided in the context
    - Do NOT invent sources

    Context:
    {context}

    Question:
    {question}

    Answer:
    """


    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"]
    )

    def format_docs(docs):
        formatted = []
        for i, doc in enumerate(docs, start=1):
            source = doc.metadata.get("source", f"document_{i}")
            formatted.append(
                f"[Source: {source}]\n{doc.page_content}"
            )
        return "\n\n".join(formatted)
    # Step 1: Retrieve docs
    retrieve_step = RunnableParallel(
        {
            "docs": retriever,
            "context": retriever | RunnableLambda(format_docs),
            "question": RunnablePassthrough(),
        }
    )
    #Step 2: generate answer + keep docs
    chain = retrieve_step | RunnableParallel(
            {
                "answer": prompt | llm | StrOutputParser(),
                "docs": RunnableLambda(lambda x: x["docs"]),
            }
        )

    return chain
