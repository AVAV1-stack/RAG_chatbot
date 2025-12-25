# RAG_Chatbot

A **Retrieval-Augmented Generation (RAG)** chatbot for PDF documents.  
This project allows you to ingest PDF files, create embeddings, and ask questions that are answered using the content of your documents.

---

## Features

- Extracts text from PDFs.
- Chunks documents for better embedding and retrieval.
- Embeds chunks using `sentence-transformers`.
- Searches for relevant chunks using **FAISS**.
- Generates answers using **OpenAI GPT-4** API (mocked responses available for testing without API key).
- End-to-end query and answer workflow.

---

## Project Structure
```
RAG_chatbot/
├── src/ # Source code
│ ├── extract.py # PDF text extraction
│ ├── chunk.py # Document chunking
│ ├── embed.py # Embeddings
│ ├── generate.py # Answer generation using OpenAI
│ ├── query.py # Query & retrieval logic
│ └── eval/ # Tests & evaluation
├── data/pdfs/ # Input PDF documents
├── index.faiss # Generated FAISS index
├── metadata.pkl # Metadata for chunks
├── venv/ # Python virtual environment (ignored)
├── .gitignore
├── README.md
└── requirements.txt

```

---

## Setup Instructions

1. **Create a virtual environment:**

```
python -m venv venv
source venv/bin/activate
```
Install dependencies:


```
pip install -r requirements.txt

```
Set your OpenAI API key (optional for live API calls):

Create a .env file in the root folder:


```
OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxx
```
Run the pipeline to create embeddings:

```
python -m src.run_pipeline
```
Run tests / evaluation:

```
python -m src.eval.test_retrieval
python -m src.eval.test_generation
python -m src.eval.test_end_to_end

```
## Notes
- Mocked responses are used when the OpenAI API key is missing or quota is exceeded.

- Make sure your PDFs are in data/pdfs/ before running the pipeline.

## License
MIT License