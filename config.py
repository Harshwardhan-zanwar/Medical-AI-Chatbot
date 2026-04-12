"""Configuration settings for the Medical Chatbot application."""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# PDF and Vector Store Paths
PDF_PATH = os.getenv("PDF_PATH", "Data/Medical_book.pdf")
CHROMA_PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./chroma_db")

# Text Processing Settings
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "50"))

# Embedding Model
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "sentence-transformers/all-MiniLM-L6-v2")

# LLM Settings (Groq)
LLM_MODEL = os.getenv("LLM_MODEL", "llama-3.3-70b-versatile")  # Updated to currently supported model
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in environment variables. Check your .env file.")

# Retrieval Settings
RETRIEVAL_K = int(os.getenv("RETRIEVAL_K", "3"))

# Flask Settings
FLASK_HOST = os.getenv("FLASK_HOST", "0.0.0.0")
FLASK_PORT = int(os.getenv("FLASK_PORT", "5000"))
FLASK_DEBUG = os.getenv("FLASK_DEBUG", "False").lower() == "true"
