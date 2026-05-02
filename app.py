import streamlit as st
import os
from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_classic.chains import RetrievalQA
from dotenv import load_dotenv

load_dotenv()

# --- Page Config ---
st.set_page_config(page_title="Study-RAG AI Assistant", layout="wide")
st.title("📚 Study-RAG Powered by Groq")
st.markdown("Upload your study materials and ask questions!")

# --- Sidebar for API Key ---
with st.sidebar:
    groq_api_key = st.text_input("Enter Groq API Key", type="password")
    model = st.selectbox("Choose Model", ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"])
    
# --- Initialize Session State ---
if "vector_store" not in st.session_state:
    st.session_state.vector_store = None

# --- File Upload Logic ---
uploaded_file = st.file_uploader("Upload a PDF study guide", type="pdf")

if uploaded_file and groq_api_key:
    if st.button("Process Document"):
        with st.spinner("Analyzing your notes..."):
            # Save temporary file
            with open("temp.pdf", "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Load and Split
            loader = PyPDFLoader("temp.pdf")
            docs = loader.load()
            text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
            final_documents = text_splitter.split_documents(docs)
            
            # Embeddings & Vector Store
            embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
            st.session_state.vector_store = FAISS.from_documents(final_documents, embeddings)
            st.success("Study materials ready!")

# --- Chat Interface ---
user_query = st.chat_input("Ask a question about your study material...")

if user_query:
    if not groq_api_key:
        st.error("Please enter your Groq API Key in the sidebar.")
    elif not st.session_state.vector_store:
        st.error("Please upload and process a document first.")
    else:
        # Define LLM
        llm = ChatGroq(groq_api_key=groq_api_key, model_name=model)
        
        # Setup Retrieval Chain
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            chain_type="stuff",
            retriever=st.session_state.vector_store.as_retriever()
        )
        
        with st.chat_message("assistant"):
            response = qa_chain.invoke(user_query)
            st.write(response["result"])