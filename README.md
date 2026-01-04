# RAG Project

This project is a Retrieval-Augmented Generation (RAG) system that allows you to chat with your documents. It uses a local vector store to perform semantic search on a collection of documents and provides relevant context to a language model to answer questions.

## Features

- **Document Loading**: Supports a wide range of document formats including:
  - PDF (`.pdf`)
  - Text (`.txt`)
  - CSV (`.csv`)
  - Excel (`.xlsx`)
  - Word (`.docx`)
  - JSON (`.json`)
- **Flexible Vector Stores**: Comes with support for FAISS.
- **Sentence Embeddings**: Utilizes `sentence-transformers` for creating high-quality text embeddings.
- **Modular Architecture**: The code is organized into modules for data loading, embedding, and vector storage, making it easy to extend and maintain.

## Getting Started

### Prerequisites

- Python 3.9 or higher
- `uv` (or `pip`) for package installation

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd <repository-name>
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
    ```

3.  **Install the dependencies:**
    ```bash
    uv pip install -r requirements.txt
    ```

## Usage

1.  **Add your documents:**
    Place all the documents you want to process into the `Data/` directory. You can create subdirectories if you wish.

2.  **Build the Vector Store:**
    To process your documents and build the FAISS vector store, run the following command. This will load your documents, create embeddings, and save them to the `faiss_store/` directory.

    ```bash
    python -m src.vectorstore
    ```
    *Note: This script will overwrite any existing vector store in `faiss_store/`.*

3.  **Query your documents:**
    Once the vector store is built, you can start asking questions. Run the interactive query script:

    ```bash
    python app.py
    ```

    You will be prompted to enter your query, and the system will return the most relevant document chunks.

## Project Structure

```
.
├── Data/                 # Directory for your input documents
│   ├── pdf/
│   └── text_files/
├── faiss_store/          # Default directory for the FAISS vector store
├── src/
│   ├── data_loader.py    # Handles loading of various document types
│   ├── embedding.py      # Manages document chunking and embedding generation
│   └── vectorstore.py    # Manages the FAISS vector store
├── app.py                # Interactive script for querying documents
├── main.py               # Basic entry point
├── requirements.txt      # Project dependencies
└── README.md             # This file
```
