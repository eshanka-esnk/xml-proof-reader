import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings, ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Import the system prompt that was moved to prompts/prompt.py
from src.app.prompts.prompt import system_prompt

load_dotenv()

# Initialize embeddings and load existing ChromaDB
def get_retriever():
    db_dir = os.getenv("CHROMA_DB_DIR", "src/app/chroma_db")
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    vectorstore = Chroma(persist_directory=db_dir, embedding_function=embeddings)
    # Search for top 3 most relevant rules
    return vectorstore.as_retriever(search_kwargs={"k": 3})

def get_llm():
    return ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.0,
        max_tokens=None,
        timeout=None,
        max_retries=2,
    )

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{text}")
])

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

def get_annotation_chain():
    """Returns the LangChain RAG pipeline for text annotation."""
    retriever = get_retriever()
    llm = get_llm()
    
    chain = (
        {"context": retriever | format_docs, "text": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )
    return chain

def analyze_text(text: str) -> str:
    """Analyzes a single piece of text and returns the XML annotated version."""
    chain = get_annotation_chain()
    # Strip any potential markdown blocks Gemini might accidentally include
    result = chain.invoke(text)
    if result.startswith("```xml"):
        result = result[6:]
    if result.startswith("```"):
        result = result[3:]
    if result.endswith("```"):
        result = result[:-3]
    return result.strip()
