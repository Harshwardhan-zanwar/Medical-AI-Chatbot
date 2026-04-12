# MediMind AI | Modular RAG Medical Chatbot 🩺

MediMind AI is a state-of-the-art, end-to-end Medical Chatbot built using **Retrieval-Augmented Generation (RAG)**. It provides domain-grounded answers from medical literature using local vector storage and high-speed LLM inference.

![MediMind UI Mockup]
<img width="1919" height="909" alt="image" src="https://github.com/user-attachments/assets/37e9e1c1-0fea-464a-b264-40ab9402bc71" />

---

## 🚀 The Workflow
The project follows a modular semantic search pipeline:
1. **Extraction**: Text is extracted from medical PDFs/Books.
2. **Chunking**: Data is split into manageable semantic chunks.
3. **Embedding**: Text is converted into vector representations using `all-MiniLM-L6-v2`.
4. **Indexing**: Vectors are stored in a local **ChromaDB** instance.
5. **Retrieval**: Relevant context is retrieved based on user queries.
6. **Generation**: **Groq (Llama 3.3)** generates accurate, grounded responses.

---

## ✨ Features
- **Modern UI**: A premium, glassmorphism-inspired chat interface with smooth animations.
- **Free for Always**: Uses local embeddings and local vector storage. Powered by Groq's free API tier.
- **Domain-Grounded**: Responses are backed by your specific medical literature, reducing hallucinations.
- **Fully Modular**: Clean code structure separating ingestion, logic, and web layers.

---

## 🛠 Tech Stack
- **Language**: Python 3.11+
- **GenAI Framework**: LangChain (Modular 0.3/1.x architecture)
- **Vector Database**: ChromaDB (Local)
- **Embeddings**: HuggingFace (MiniLM-L6)
- **LLM**: Groq (Llama-3.3-70b)
- **Web App**: Flask

---

## 📦 Project Structure
```text
Medical-AI-Chatbot/
├── Data/               # Put your Medical PDFs here
├── chroma_db/          # Automated local vector storage
├── research/           # Notebooks for experimentation
├── src/
│   ├── helper.py       # Modular data processing functions
│   └── prompt.py       # Custom medical AI persona
├── static/             # Premium CSS and assets
├── templates/          # Modern Chat UI
├── .env                # API Credentials
├── app.py              # Flask Web Application
├── config.py           # Centralized environment settings
├── store_index.py      # The indexing pipeline script
└── requirements.txt    # Project dependencies
```

---

## ⚙️ Setup Instructions

### 1. Clone & Install
```bash
git clone https://github.com/Harshwardhan-zanwar/Medical-AI-Chatbot.git
cd Medical-AI-Chatbot
pip install -r requirements.txt
```

### 2. Configure Environment
Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_free_groq_api_key
```

### 3. Build the Knowledge Base
Place your medical PDFs in the `Data/` folder, then run the indexing pipeline:
```bash
python store_index.py
```

### 4. Launch the App
```bash
python app.py
```
Visit **[http://localhost:5000](http://localhost:5000)** in your browser.

---

## 📜 Credits
Special thanks to the open-source contributors of LangChain, Groq, and ChromaDB.
