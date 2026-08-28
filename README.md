# 📚 Study-RAG AI Assistant

An interactive Retrieval-Augmented Generation (RAG) study assistant built with Streamlit, LangChain, FAISS, and Groq. This application allows users to upload PDF study materials and ask questions to receive accurate, context-aware answers powered by high-speed LLMs.

---

---
### live demo link
 [https://www.loom.com/share/bfe02746a8114bccb816297f19d2a2db]



https://github.com/user-attachments/assets/dffb885f-9ffe-4311-9da7-82f90810e1be



 
---

## 🌟 Features

* **PDF Ingestion:** Extract and chunk text from uploaded PDF study guides.
* **Fast Vector Search:** Embedded using HuggingFace's `all-MiniLM-L6-v2` and indexed via FAISS for high-speed local retrieval.
* **Groq Integration:** Powered by Groq's low-latency inference using models such as `llama-3.3-70b-versatile` and `mixtral-8x7b-32768`.
* **Interactive UI:** Clean user interface with sidebar configuration and chat capabilities built on Streamlit.

---

## 🛠️ Prerequisites

* Python 3.9+
* A valid **Groq API Key** (Get one at [console.groq.com](https://console.groq.com/))

---

## 📦 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/study-rag-assistant.git](https://github.com/your-username/study-rag-assistant.git)
   cd study-rag-assistant

---
Create and activate a virtual environment:
Bash

# On macOS/Linux
python -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate

----

Install dependencies:
Bash

pip install streamlit langchain-groq langchain-community langchain-text-splitters faiss-cpu sentence-transformers python-dotenv pypdf

---
Set up Environment Variables (Optional):
Create a .env file in the root directory if you want to store your API keys locally:
Code snippet

GROQ_API_KEY=your_groq_api_key_here

----
