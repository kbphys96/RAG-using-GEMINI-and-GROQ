# Docu-Chat with Groq and Gemini (💬)

Chat with your PDFs using a fast, simple Retrieval-Augmented Generation (RAG) app. Streamlit powers the UI, LangChain wires the RAG pipeline, Groq runs Gemma 2 for lightning-fast generation, and Google’s Gemini (embedding-001) provides high-quality embeddings.

## Features (✨)
- PDF Upload: Add your PDFs for processing
- Intelligent Q&A: Ask questions about your document content
- Fast Responses: Groq + Gemma 2 for near-instant generation
- High-Quality Embeddings: Google Gemini (embedding-001)
- Real-Time Chat: Conversational interface to interact with your document

## Prerequisites (🚀)
- Python 3.8+
- pip

## Installation (🔧)
1) Clone the repository (or create a new project folder).
2) Create a virtual environment:
   - Windows:
     ```
     python -m venv venv
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```
     python -m venv venv
     source venv/bin/activate
     ```
3) Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## API Key Configuration (🔑)
1) Create a folder named `.streamlit` in the project root.
2) Inside it, create a file named `secrets.toml`.
3) Add your API keys:
   ```
   GROQ_API_KEY = "your_groq_api_key_here"
   GOOGLE_API_KEY = "your_google_api_key_here"
   ```
- Get a Groq API key: https://console.groq.com
- Get a Google API key: https://aistudio.google.com

Streamlit will automatically load these keys via `st.secrets`.

## How to Run (▶️)
Make sure your virtual environment is active, then start the app:
```
streamlit run app.py
```
Open the URL shown in your terminal (usually http://localhost:8501).

## Usage (🧭)
1) Upload a PDF in the sidebar or main panel
2) Wait for indexing/embedding to complete
3) Ask questions in the chat and iterate as needed

## Tech Stack (🧩)
- UI: Streamlit
- RAG Orchestration: LangChain
- LLM Inference: Groq (Gemma 2)
- Embeddings: Google Gemini (embedding-001)

## Troubleshooting (🛠️)
- Missing API keys: Ensure `.streamlit/secrets.toml` exists with valid keys
- Import errors: Re-run `pip install -r requirements.txt` in the active venv
- Rate limits/invalid key: Check your Groq/Google quotas and key validity
- Large PDFs: Consider splitting very large PDFs or reducing chunk size in code

---

Happy chatting with your docs! (📄🤖)
