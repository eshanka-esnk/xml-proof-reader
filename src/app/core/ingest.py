import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from src.app.helpers.ingest_helpers import load_pdf, chunk_documents, save_to_chromadb


load_dotenv()

def ingest_style_guide(pdf_path: str, db_dir: str, embedding_model: str) -> Chroma:
    documents = load_pdf(pdf_path)
    chunks = chunk_documents(documents)
    vectorstore = save_to_chromadb(chunks, db_dir, embedding_model)
    print("Ingestion complete!")
    return vectorstore