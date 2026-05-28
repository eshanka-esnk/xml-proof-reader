import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

def ingest_style_guide():
    """Reads the style guide PDF, chunks it, and stores embeddings in ChromaDB."""
    pdf_path = os.getenv("STYLE_GUIDE_PATH", "src/app/sources/Style Guide.pdf")
    db_dir = os.getenv("CHROMA_DB_DIR", "src/app/chroma_db")
    
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"Style guide not found at: {pdf_path}")

    print(f"Loading document from {pdf_path}...")
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    
    print(f"Splitting {len(documents)} pages into chunks...")
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True
    )
    chunks = text_splitter.split_documents(documents)
    
    print(f"Generated {len(chunks)} chunks. Generating embeddings and storing in ChromaDB at {db_dir}...")
    
    # Initialize the Google GenAI embedding model
    embeddings = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")
    
    # Create or update ChromaDB vector store
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=db_dir
    )
    
    print("Ingestion complete!")
    return vectorstore

if __name__ == "__main__":
    ingest_style_guide()
