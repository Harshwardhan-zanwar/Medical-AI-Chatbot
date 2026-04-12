from flask import Flask, render_template, jsonify, request
from src.helper import download_hugging_face_embeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from src.prompt import system_prompt
from config import (
    CHROMA_PERSIST_DIR,
    LLM_MODEL,
    GROQ_API_KEY,
    RETRIEVAL_K,
    FLASK_HOST,
    FLASK_PORT,
    FLASK_DEBUG
)
import os

app = Flask(__name__)

# Initialize components
embeddings = download_hugging_face_embeddings()

# Load vector store if it exists
if os.path.exists(CHROMA_PERSIST_DIR):
    vectorstore = Chroma(
        persist_directory=CHROMA_PERSIST_DIR,
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever(search_kwargs={'k': RETRIEVAL_K})
else:
    vectorstore = None
    retriever = None

# Initialize LLM (Groq)
llm = ChatGroq(
    model=LLM_MODEL,
    temperature=0.4,
    api_key=GROQ_API_KEY
)

# Create RAG Chain
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
])

question_answer_chain = create_stuff_documents_chain(llm, prompt)

@app.route("/")
def index():
    return render_template('chat.html')

@app.route("/get", methods=["GET", "POST"])
def chat():
    if not retriever:
        return "System Error: Vector database not found. Please run store_index.py first."
    
    msg = request.form["msg"]
    input_text = msg
    
    try:
        rag_chain = create_retrieval_chain(retriever, question_answer_chain)
        response = rag_chain.invoke({"input": input_text})
        return str(response["answer"])
    except Exception as e:
        print(f"Error: {e}")
        return "Sorry, I encountered an error while processing your request."

if __name__ == '__main__':
    app.run(host=FLASK_HOST, port=FLASK_PORT, debug=FLASK_DEBUG)
