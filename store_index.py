from src.helper import load_pdf, text_split, download_hugging_face_embeddings
from langchain_chroma import Chroma
import os
from dotenv import load_dotenv

load_dotenv()

from config import PDF_PATH, CHROMA_PERSIST_DIR, CHUNK_SIZE, CHUNK_OVERLAP, EMBEDDING_MODEL
import os

# DATA_PATH should be the directory where PDFs are stored
DATA_PATH = os.path.dirname(PDF_PATH) if os.path.dirname(PDF_PATH) else "Data/"

def start_indexing():
    # 1. Load Data
    print("Extracting data from PDFs...")
    extracted_data = load_pdf(DATA_PATH)
    
    if not extracted_data:
        print(f"No PDF files found in {DATA_PATH}. Please add some medical books.")
        return

    # 2. Split Text into Chunks
    print("Splitting text into chunks...")
    text_chunks = text_split(extracted_data)
    print(f"Created {len(text_chunks)} text chunks.")

    # 3. Download Embeddings
    print("Initializing embedding model...")
    embeddings = download_hugging_face_embeddings()

    # 4. Store in ChromaDB
    print(f"Creating Chroma vector store in {CHROMA_PERSIST_DIR}...")
    vectorstore = Chroma.from_documents(
        documents=text_chunks,
        embedding=embeddings,
        persist_directory=CHROMA_PERSIST_DIR
    )
    
    print("Indexing completed successfully!")

if __name__ == "__main__":
    start_indexing()
