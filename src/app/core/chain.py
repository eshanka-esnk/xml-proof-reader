from langchain_core.runnables import RunnableSerializable
from langchain_core.output_parsers import StrOutputParser
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from src.app.helpers.chain_helpers import format_docs

def get_chain(retriever: VectorStoreRetriever, llm: ChatGoogleGenerativeAI, prompt: ChatPromptTemplate) -> RunnableSerializable:
    chain = (
        {
            "context": (lambda x: x["text"]) | retriever | format_docs, 
            "text": lambda x: x["text"], 
            "lang": lambda x: x["lang"]
        } 
        | prompt 
        | llm 
        | StrOutputParser()
    )
    return chain