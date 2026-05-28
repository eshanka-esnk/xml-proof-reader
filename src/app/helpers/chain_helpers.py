import os
from typing import List
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_core.vectorstores import VectorStoreRetriever
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from src.app.prompts.prompt import system_prompt


def get_retriever() -> VectorStoreRetriever:
    db_dir = os.getenv("CHROMA_DB_DIR")
    embedding_model = os.getenv("EMBEDDING_MODEL_NAME")
    embeddings = GoogleGenerativeAIEmbeddings(model=embedding_model)
    vectorstore = Chroma(persist_directory=db_dir, embedding_function=embeddings)
    return vectorstore.as_retriever(search_kwargs={"k": 5})

def get_llm() -> ChatGoogleGenerativeAI:
    model_name = os.getenv("GEMINI_MODEL_NAME")
    return ChatGoogleGenerativeAI(
        model=model_name,
        temperature=0.0,
        max_retries=2,
    )

def get_prompt_template() -> ChatPromptTemplate:
    return ChatPromptTemplate.from_messages(
        [("system", system_prompt), ("human", "Language: {lang}\nText: {text}")]
    )

def format_docs(docs: List[Document]) -> str:
    return "\n\n".join(doc.page_content for doc in docs)

def clean_llm_output(result: str) -> str:
    if result.startswith("```xml"):
        result = result[6:]
    if result.startswith("```"):
        result = result[3:]
    if result.endswith("```"):
        result = result[:-3]
    return result.strip()