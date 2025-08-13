import streamlit as st
import os
import asyncio  # Import the asyncio library
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import HumanMessage, AIMessage



# --- Set up an event loop for the current thread ---
# This is the most crucial part to fix the error.
try:
    loop = asyncio.get_running_loop()
except RuntimeError:
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
# --- End of event loop setup ---
if not os.path.exists("temp"):
    os.makedirs("temp")

# --- API Key Setup ---
# It's best practice to use Streamlit's secrets management for API keys
# Create a .streamlit/secrets.toml file and add your keys:
# GROQ_API_KEY = "your_groq_api_key"
# GOOGLE_API_KEY = "your_google_api_key"

try:
    groq_api_key = st.secrets["GROQ_API_KEY"]
    google_api_key = st.secrets["GOOGLE_API_KEY"]
except KeyError as e:
    st.error(f"Missing API key. Please add '{e.args[0]}' to your .streamlit/secrets.toml file.")
    st.stop()

# --- Functions ---
def get_vector_store(uploaded_file):
    """Loads, splits, and embeds the PDF to create a vector store."""
    if uploaded_file:
        file_path = os.path.join("temp", uploaded_file.name)
        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        loader = PyPDFLoader(file_path)
        docs = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
        splits = text_splitter.split_documents(docs)

        embedding_model = GoogleGenerativeAIEmbeddings(model="models/embedding-001", api_key=google_api_key)
        vector_store = FAISS.from_documents(documents=splits, embedding=embedding_model)
        os.remove(file_path) # Clean up the temporary file
        return vector_store
    return None

def get_rag_chain(vector_store):
    """Initializes and returns the RAG chain."""
    if vector_store:
        llm = ChatGroq(model="gemma2-9b-it", temperature=0, api_key=groq_api_key)
        retriever = vector_store.as_retriever()
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", "You are an AI assistant. Answer the user's question based on the provided context only. If you cannot find the answer in the context, politely state that you do not have enough information."),
            ("human", "Context: {context}\nQuestion: {input}")
        ])
        
        document_chain = create_stuff_documents_chain(llm, prompt)
        rag_chain = create_retrieval_chain(retriever, document_chain)
        return rag_chain
    return None

# --- Streamlit UI ---
st.set_page_config(page_title="Document Q&A with Gemma & Groq")
st.title("📄 Document Q&A with Gemma & Groq")

# File uploader section
uploaded_file = st.sidebar.file_uploader("Upload a PDF document", type="pdf")
if uploaded_file:
    with st.spinner("Processing document..."):
        if "vector_store" not in st.session_state or st.session_state.vector_store_name != uploaded_file.name:
            st.session_state.vector_store = get_vector_store(uploaded_file)
            st.session_state.vector_store_name = uploaded_file.name
            st.session_state.rag_chain = get_rag_chain(st.session_state.vector_store)
            st.session_state.chat_history = []
            st.sidebar.success("Document processed!")

# Main chat interface
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "rag_chain" not in st.session_state or st.session_state.rag_chain is None:
    st.info("Please upload a PDF to begin.")
else:
    for message in st.session_state.chat_history:
        if isinstance(message, HumanMessage):
            with st.chat_message("user"):
                st.markdown(message.content)
        elif isinstance(message, AIMessage):
            with st.chat_message("assistant"):
                st.markdown(message.content)

    if prompt := st.chat_input("Ask a question about the document..."):
        with st.chat_message("user"):
            st.markdown(prompt)
        
        st.session_state.chat_history.append(HumanMessage(content=prompt))
        
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_chain.invoke({"input": prompt})
                answer = response.get("answer", "I couldn't find an answer in the document.")
                st.markdown(answer)
                st.session_state.chat_history.append(AIMessage(content=answer))