
# Multimodal Retrieval-Augmented Generation (RAG) System

## Project Overview

This project implements an advanced **Multimodal Retrieval-Augmented Generation (RAG) system** designed to understand and synthesize information from complex documents containing text, tables, and images.

Modern enterprise knowledge bases, scientific reports, and research papers frequently contain multimodal content. Traditional text-only retrieval systems fail to capture the full context present in such documents. This system addresses that challenge by integrating multimodal data processing, cross-modal retrieval, and contextual answer generation.

The system ingests multimodal documents such as PDFs, images, and text files, extracts structured content using document parsing and OCR techniques, generates embeddings using a multimodal embedding model, stores the embeddings in a vector database, retrieves relevant content for a query, and generates responses using a language model.

The entire system is exposed through a **REST API built with FastAPI** and is fully containerized using **Docker** to ensure reproducibility and portability.

---

# Objectives

The main objectives of this project are:

* Build a multimodal document processing pipeline capable of handling text, tables, and images.
* Implement OCR to extract textual content from images.
* Generate embeddings for multiple modalities using a shared semantic embedding model.
* Store embeddings in a vector database with rich metadata.
* Enable cross-modal retrieval where text queries can retrieve relevant images and tables.
* Generate answers grounded in retrieved multimodal context.
* Provide an accessible REST API for querying the system.
* Package the system in Docker for easy deployment.

---

# Key Features

## Multimodal Document Ingestion

The system supports ingestion of multiple document types including:

* PDF documents
* PNG and JPEG images
* Plain text files

The ingestion pipeline extracts structured information including text, images, and tables while preserving document metadata such as page numbers and document identifiers.

## Optical Character Recognition (OCR)

Images embedded within documents and standalone images are processed using **Tesseract OCR** to extract textual information. This ensures that textual information inside images is not lost during document ingestion.

## Table Extraction

Tabular data within PDF documents is extracted using **pdfplumber** and preserved in a structured format.

## Multimodal Embeddings

Embeddings for text, tables, and images are generated using a **CLIP-based embedding model** from the `sentence-transformers` library. The model places text and image data into a shared embedding space enabling cross-modal retrieval.

## Vector Database

Embeddings are stored in a vector database using **ChromaDB**. Each stored vector includes metadata such as:

* document ID
* page number
* content type (text, image, table)

This metadata allows accurate reconstruction of the context during retrieval.

## Cross-Modal Retrieval

The retriever accepts a natural language query and retrieves relevant items across multiple modalities, including:

* text chunks
* images
* tables

Retrieved results are ranked based on semantic similarity.

## Response Generation

The generator module synthesizes an answer using the retrieved context. The generated response references the source documents to ensure traceability.

## REST API

The system exposes its functionality through a **FastAPI REST API**.

The API endpoint accepts a query and returns:

* generated answer
* supporting sources
* document references

## Query Logging

Each query processed by the system is recorded in a log file (`route_log.jsonl`). This log contains timestamps, queries, and retrieval metadata for monitoring and evaluation purposes.

## Containerized Deployment

The entire application is containerized using **Docker** and orchestrated with **docker-compose**. This ensures the system can be easily deployed and reproduced in different environments.

---

# System Architecture

The system follows a modular architecture consisting of the following stages:

```
Document Ingestion
        │
        ▼
Content Extraction
(Text, Images, Tables)
        │
        ▼
Embedding Generation
(CLIP-based embeddings)
        │
        ▼
Vector Storage
(ChromaDB)
        │
        ▼
Query Processing
        │
        ▼
Cross-modal Retrieval
        │
        ▼
Answer Generation
        │
        ▼
REST API Response
```

Each stage of the pipeline is implemented as an independent module to ensure modularity and maintainability.

---

# Project Structure

```
multimodal-rag-system
│
├── src
│   ├── api
│   │   └── main.py
│   │
│   ├── ingestion
│   │   ├── document_parser.py
│   │   └── image_processor.py
│   │
│   ├── embeddings
│   │   └── model_loader.py
│   │
│   ├── retrieval
│   │   └── retriever.py
│   │
│   ├── generation
│   │   └── generator.py
│   │
│   └── vector_store
│       └── chroma_manager.py
│
├── tests
│   ├── test_ingestion.py
│   └── test_api.py
│
├── sample_documents
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── evaluation.py
├── route_log.jsonl
├── README.md
├── ARCHITECTURE.md
├── submission.yml
└── .env.example
```

---

# Technology Stack

| Component            | Technology                   |
| -------------------- | ---------------------------- |
| Programming Language | Python                       |
| Web Framework        | FastAPI                      |
| Document Parsing     | PyMuPDF                      |
| Table Extraction     | pdfplumber                   |
| OCR                  | pytesseract                  |
| Image Processing     | Pillow                       |
| Embeddings           | sentence-transformers (CLIP) |
| Vector Database      | ChromaDB                     |
| Testing              | pytest                       |
| Containerization     | Docker                       |

---

# Installation

## Clone the Repository

```
git clone <repository-url>
cd multimodal-rag-system
```

## Create Virtual Environment

```
python -m venv venv
```

## Activate Environment

Windows:

```
venv\Scripts\activate
```

Linux / Mac:

```
source venv/bin/activate
```

## Install Dependencies

```
pip install -r requirements.txt
```

---

# Running the Application with Docker

Build the container:

```
docker-compose build
```

Start the application:

```
docker-compose up
```

The API server will start at:

```
http://localhost:8000
```

API documentation can be accessed at:

```
http://localhost:8000/docs
```

---

# API Usage

## Query Endpoint

```
POST /query
```

### Request Example

```
{
  "query": "What is the transformer architecture?"
}
```

### Response Example

```
{
  "answer": "The Transformer architecture replaces recurrent networks with attention mechanisms.",
  "sources": [
    {
      "document_id": "research_paper.pdf",
      "page_number": 3,
      "content_type": "text",
      "snippet": "The Transformer relies entirely on attention mechanisms..."
    }
  ]
}
```

---

# Evaluation

An evaluation script is provided to measure retrieval performance.

Run the evaluation:

```
python evaluation.py
```

This script tests the retrieval pipeline against a curated set of queries.

---

# Running Tests

The project includes automated unit tests.

Run the tests:

```
pytest
```

The test suite verifies:

* ingestion pipeline
* API functionality
* retrieval logic

---

# Environment Variables

The system supports configuration via environment variables.

Create a `.env` file with the following structure:

```
OPENAI_API_KEY=your_api_key_here
```

A template file is provided as `.env.example`.

---

# Query Logging

All API queries are logged to:

```
route_log.jsonl
```

Example log entry:

```
{"timestamp": "2026-03-10T08:48:16", "query": "What is the transformer architecture?", "num_sources": 5}
```

---

# Limitations

Despite providing a robust multimodal retrieval pipeline, the system has several limitations:

1. The generator currently relies on a text-based language model rather than a fully integrated vision-language model.
2. Image understanding is limited to embedding similarity rather than full visual reasoning.
3. Retrieval performance depends heavily on the quality of document chunking.
4. The system currently operates with a local vector database and may require scaling adjustments for large production datasets.
5. OCR accuracy depends on image quality and may introduce noise in extracted text.

---

# Future Improvements

Potential enhancements include:

* Integration of advanced vision-language models such as LLaVA or GPT-4V
* Improved multimodal context formatting
* Advanced re-ranking strategies for retrieval results
* Distributed vector database support
* Improved evaluation metrics for multimodal retrieval

---

# Conclusion

This project demonstrates the design and implementation of a complete multimodal RAG system capable of ingesting complex documents, extracting multimodal information, performing semantic retrieval, and generating contextual answers through a REST API.

The system showcases key techniques used in modern AI knowledge systems including multimodal embeddings, OCR-based document understanding, vector search, and containerized deployment.

The modular architecture ensures that the system can be extended to support larger datasets, more advanced multimodal models, and production-scale deployments.

