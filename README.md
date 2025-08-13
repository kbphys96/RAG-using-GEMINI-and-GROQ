Docu-Chat with Groq and Gemini 💬
This project is a simple yet powerful Retrieval-Augmented Generation (RAG) application that allows you to chat with your PDF documents. It uses a Streamlit front-end for a user-friendly interface, LangChain to build the RAG pipeline, Groq for lightning-fast large language model inference with Gemma 2, and Google's Gemini for robust document embeddings.

✨ Features
PDF Upload: Easily upload your PDF documents to be processed.

Intelligent Q&A: Ask questions about the content of your uploaded document.

Fast Responses: Leverages the Groq API for near-instantaneous text generation.

High-Quality Embeddings: Utilizes the Google Gemini model (embedding-001) to create accurate vector representations of your document text.

Real-Time Chat: A conversational chat interface to interact with your document.

🚀 Prerequisites
Before you begin, ensure you have the following installed:

Python 3.8 or higher

pip (Python package manager)

🔧 Installation
Clone the repository (if applicable) or create a new project folder.

Create a virtual environment to manage project dependencies.

python -m venv venv

Activate the virtual environment.

On Windows:

venv\Scripts\activate

On macOS and Linux:

source venv/bin/activate

Install the required packages from the requirements.txt file.

pip install -r requirements.txt

🔑 API Key Configuration
To use the Groq and Google Gemini APIs, you need to set up your API keys.

Create a folder named .streamlit in the root directory of your project (the same folder where your app.py file is).

Create a file inside this new folder named secrets.toml.

Open secrets.toml and add your API keys in the following format:

GROQ_API_KEY = "your_groq_api_key_here"
GOOGLE_API_KEY = "your_google_api_key_here"

You can get a Groq API key from the Groq Console.

You can get a Google API key from the Google AI Studio.

Save the file. Your Streamlit app will automatically load these keys.

▶️ How to Run
After completing the installation and API key setup, you can launch the application with a single command.

Make sure your virtual environment is active, then run:

streamlit run app.py

The application will open in your default web browser. You can now upload a PDF and start asking questions!