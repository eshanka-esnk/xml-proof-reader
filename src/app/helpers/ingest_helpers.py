import os
from typing import List
from langchain_core.documents import Document
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings


def load_pdf(pdf_path: str) -> List[Document]:
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Style guide not found at: {pdf_path}")
    print(f"Loading document from {pdf_path}...")
    try:
        loader = PyPDFLoader(pdf_path)
        return loader.load()
    except Exception as e:
        raise RuntimeError(f"Failed to read or parse the PDF at {pdf_path}. Ensure it is a valid PDF. Details: {e}")

def chunk_documents(documents: List[Document], chunk_size: int = 600, chunk_overlap: int = 50) -> List[Document]:
    print(f"Splitting {len(documents)} pages into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        separators=["\n\n", "\n \n", "\n", " ", ""],
        chunk_size=chunk_size, 
        chunk_overlap=chunk_overlap, 
        add_start_index=True
    )
    return text_splitter.split_documents(documents)

def save_to_chromadb(chunks: List[Document], db_dir: str, embedding_model_name: str) -> Chroma:
    print(f"Generated {len(chunks)} chunks. Generating embeddings and storing in ChromaDB at {db_dir}...")
    try:
        embeddings = GoogleGenerativeAIEmbeddings(model=embedding_model_name)
        vectorstore = Chroma.from_documents(documents=chunks, embedding=embeddings, persist_directory=db_dir)
        return vectorstore
    except Exception as e:
        raise RuntimeError(f"Failed to generate embeddings or save to ChromaDB. Ensure your GEMINI_API_KEY is valid. Details: {e}")