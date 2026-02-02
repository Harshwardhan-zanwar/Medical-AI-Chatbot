"""RAG Service Module - Handles knowledge base initialization and querying."""
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_groq import ChatGroq
from config import (
    CHROMA_PERSIST_DIR,
    EMBEDDING_MODEL,
    LLM_MODEL,
    GROQ_API_KEY,
    RETRIEVAL_K
)


class RAGService:
    """Service class for RAG operations."""
    
    def __init__(self):
        """Initialize the RAG service with vector store, retriever, and chain."""
        self.embeddings = None
        self.vectorstore = None
        self.retriever = None
        self.llm = None
        self.rag_chain = None
        self._initialize()
    
    def _initialize(self):
        """Initialize all RAG components."""
        # Load embeddings
        print("Loading embeddings...")
        self.embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
        
        # Load ChromaDB vector store
        print(f"Loading ChromaDB from {CHROMA_PERSIST_DIR}...")
        self.vectorstore = Chroma(
            persist_directory=CHROMA_PERSIST_DIR,
            embedding_function=self.embeddings
        )
        
        # Create retriever
        self.retriever = self.vectorstore.as_retriever(
            search_kwargs={"k": RETRIEVAL_K}
        )
        
        # Initialize LLM
        print(f"Initializing LLM ({LLM_MODEL})...")
        self.llm = ChatGroq(
            model=LLM_MODEL,
            temperature=0,
            api_key=GROQ_API_KEY
        )
        
        # Create RAG chain
        print("Creating RAG chain...")
        system_prompt = (
            "You are a medical assistant. Use the given context from medical documents to answer the question. "
            "If the answer is not in the context, say you don't know. Be concise and accurate. "
            "Context: {context}"
        )
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("human", "{input}")
        ])
        question_answer_chain = create_stuff_documents_chain(self.llm, prompt)
        self.rag_chain = create_retrieval_chain(self.retriever, question_answer_chain)
        print("RAG service initialized successfully!")
    
    def query(self, question: str):
        """
        Query the RAG system with a question.
        
        Args:
            question (str): The user's question
            
        Returns:
            dict: Contains 'answer' and 'context' (source documents)
        """
        if not self.rag_chain:
            raise RuntimeError("RAG chain not initialized. Call _initialize() first.")
        
        result = self.rag_chain.invoke({"input": question})
        return {
            "answer": result.get("answer", ""),
            "sources": result.get("context", []),
            "num_sources": len(result.get("context", []))
        }


# Global RAG service instance (singleton pattern)
_rag_service = None

def get_rag_service():
    """Get or create the global RAG service instance."""
    global _rag_service
    if _rag_service is None:
        _rag_service = RAGService()
    return _rag_service
