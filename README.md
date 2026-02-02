Medical Chatbot
A Flask-based web application that provides a conversational interface for answering medical questions using Retrieval-Augmented Generation (RAG) technology. The chatbot leverages a pre-built knowledge base of medical documents to provide accurate, context-aware responses.

Features
Interactive Chat Interface: Web-based UI for easy interaction with the chatbot.
RAG-Powered Responses: Uses retrieval-augmented generation to provide informed answers based on medical documents.
RESTful API: Exposes endpoints for chat queries and health checks.
Vector Search: Employs ChromaDB for efficient document retrieval.
LLM Integration: Powered by Groq's language models for natural language processing.
Installation
Clone the repository:


git clone <repository-url>
cd medical-chatbot
Install dependencies:


pip install -r requirements.txt
Note: Ensure you have Python 3.8+ installed. The main dependencies include:

Flask
LangChain (langchain_classic, langchain_huggingface, langchain_chroma, langchain_groq)
HuggingFace embeddings
ChromaDB
Set up configuration:

Create a config.py file with the following variables:

FLASK_HOST = '0.0.0.0'
FLASK_PORT = 5000
FLASK_DEBUG = True

CHROMA_PERSIST_DIR = './chroma_db'  # Path to ChromaDB persistence directory
EMBEDDING_MODEL = 'sentence-transformers/all-MiniLM-L6-v2'  # HuggingFace embedding model
LLM_MODEL = 'llama3-8b-8192'  # Groq model name
GROQ_API_KEY = 'your-groq-api-key'  # Your Groq API key
RETRIEVAL_K = 3  # Number of documents to retrieve
Prepare the knowledge base:

Ensure your ChromaDB vector store is populated with medical documents at the specified CHROMA_PERSIST_DIR.
Usage
Run the application:


python app.py
The server will start on http://localhost:5000 (or the configured host/port).

Access the chat interface:

Open your browser and navigate to http://localhost:5000 to use the web-based chat interface.
API Usage:

Use the /api/chat endpoint to send questions programmatically.
API Endpoints
GET /
Renders the main chat interface.

POST /api/chat
Handles chat queries.

Request Body (JSON):


{
  "question": "What are the symptoms of diabetes?"
}
Response (JSON):


{
  "success": true,
  "question": "What are the symptoms of diabetes?",
  "answer": "Diabetes symptoms include frequent urination, excessive thirst, and fatigue.",
  "num_sources": 3,
  "sources": [
    {
      "page_content": "Document excerpt...",
      "metadata": {...}
    }
  ]
}
Error Response:


{
  "success": false,
  "error": "Error message"
}
GET /api/health
Health check endpoint.

Response (JSON):


{
  "status": "healthy",
  "service": "Medical Chatbot API"
}
Configuration
Customize the application behavior through the config.py file:

FLASK_HOST, FLASK_PORT, FLASK_DEBUG: Flask server settings.
CHROMA_PERSIST_DIR: Directory where ChromaDB stores the vector database.
EMBEDDING_MODEL: HuggingFace model for generating embeddings.
LLM_MODEL: Groq language model to use.
GROQ_API_KEY: Your API key for Groq services.
RETRIEVAL_K: Number of relevant documents to retrieve for each query.
Contributing
Fork the repository.
Create a feature branch (git checkout -b feature/new-feature).
Commit your changes (git commit -am 'Add new feature').
Push to the branch (git push origin feature/new-feature).
Create a new Pull Request.
