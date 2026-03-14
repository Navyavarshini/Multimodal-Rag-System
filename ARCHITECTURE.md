System Architecture Documentation

Multimodal Retrieval-Augmented Generation (RAG) System

1. System Overview

This project implements a Multimodal Retrieval-Augmented Generation (RAG) system capable of processing and understanding documents that contain multiple data modalities such as:

Text

Tables

Images

The system extracts structured information from these multimodal documents, converts the information into vector embeddings, stores the embeddings in a vector database, retrieves relevant information for user queries, and generates contextual answers based on the retrieved content.

The architecture follows a modular pipeline design, where each stage performs a specific responsibility. This design ensures scalability, maintainability, and ease of testing.

The main pipeline stages are:

Document Ingestion

Content Extraction

Embedding Generation

Vector Indexing

Cross-Modal Retrieval

Answer Generation

API Response Delivery

Each of these stages is implemented as an independent module within the project structure.

2. High-Level System Architecture

The overall architecture of the system follows a sequential pipeline where documents are processed and indexed before being queried.

System workflow:

Document Collection
→ Document Parsing
→ Content Extraction (Text, Images, Tables)
→ Embedding Generation
→ Vector Storage
→ Query Processing
→ Cross-Modal Retrieval
→ Answer Generation
→ API Response

This architecture ensures that all content types are processed uniformly and can be retrieved semantically using vector similarity search.

3. Data Ingestion Pipeline

The ingestion pipeline is responsible for processing raw documents and extracting multimodal content.

Supported input formats include:

PDF documents

PNG/JPEG images

Plain text files

The ingestion pipeline performs the following tasks:

Parsing PDF documents using PyMuPDF.

Extracting text content from document pages.

Extracting images embedded in PDF pages.

Performing OCR on images to recover text content.

Extracting tabular data using pdfplumber.

Processing standalone images using an image processor module.

Parsing plain text files directly into document chunks.

Each extracted item is stored as a structured record containing:

document identifier

page number

content type

extracted content

This structured representation ensures that metadata is preserved throughout the retrieval process.

4. Content Extraction

Content extraction separates the different modalities contained within the documents.

The system processes three main content types:

Text Content
Text is extracted directly from PDF pages or text files. Long sections of text are treated as document chunks that will later be embedded.

Image Content
Images embedded in documents or provided as standalone files are extracted and stored. These images are referenced using file paths so that they can later be passed to multimodal models if needed.

Table Content
Tables are extracted using pdfplumber. Table rows and columns are converted into structured text representations while preserving their relational structure.

This multimodal extraction step ensures that all meaningful information within a document is preserved.

5. Optical Character Recognition (OCR)

OCR is used to extract text from images that contain textual information.

The OCR pipeline uses the pytesseract library, which is a Python wrapper around the Tesseract OCR engine.

OCR processing is applied to:

images embedded in PDF files

standalone image documents

If text is detected within an image, it is stored as an additional text entry in the dataset with the same document metadata.

This allows textual information embedded inside diagrams, charts, or scanned pages to be indexed and retrieved.

6. Embedding Generation

The embedding module converts extracted content into vector representations.

The system uses a CLIP-based embedding model from the sentence-transformers library. CLIP models are capable of representing both text and images within a shared semantic vector space.

This enables cross-modal search where:

text queries can retrieve images

images can be semantically linked with related textual descriptions

Each piece of extracted content is transformed into a vector embedding that captures its semantic meaning.

7. Vector Database and Indexing

Generated embeddings are stored in a vector database managed by ChromaDB.

The vector database performs the following functions:

storing embeddings

indexing vectors for similarity search

associating vectors with metadata

Metadata stored alongside each vector includes:

document ID

page number

content type

raw content reference

This metadata enables accurate reconstruction of document context during retrieval.

The database supports efficient nearest-neighbor search, allowing the system to retrieve semantically similar content for a given query.

8. Cross-Modal Retrieval

The retrieval module accepts user queries and retrieves relevant information from the vector database.

The retrieval process works as follows:

The user query is converted into an embedding using the same embedding model used during indexing.

The query embedding is compared against stored embeddings in the vector database.

The system retrieves the most semantically similar items across multiple modalities.

Retrieved results may include text chunks, images, and tables.

The retrieved items are ranked based on similarity scores.

The top results are selected and passed to the generation module as contextual information.

9. Answer Generation

The generator module is responsible for synthesizing an answer using the retrieved context.

The generation process includes:

Collecting relevant context items retrieved by the retriever.

Formatting the context into a structured prompt.

Passing the prompt to the language generation model.

Producing a natural language response.

The response is designed to reference relevant information from the retrieved sources.

The generator also ensures that excessively long contexts are truncated to maintain generation efficiency.

10. API Layer

The system exposes its functionality through a FastAPI REST API.

The API acts as the interface between users and the retrieval system.

The main endpoint provided by the API is:

POST /query

The endpoint performs the following steps:

Receives the user query.

Calls the retrieval module to find relevant content.

Sends retrieved context to the generator module.

Returns the generated answer along with source references.

The API response contains:

generated answer

document sources

page numbers

content type

context snippets

This ensures that answers remain traceable to their original sources.

11. Query Logging System

The system logs each API query to a file called:

route_log.jsonl

Each log entry contains:

timestamp

user query

number of retrieved sources

This log file enables monitoring, debugging, and evaluation of system usage.

12. Evaluation Framework

An evaluation script is included to test the performance of the retrieval pipeline.

The evaluation measures retrieval quality using curated queries. It verifies whether relevant documents, tables, and images are successfully retrieved.

This allows developers to assess the effectiveness of the embedding and retrieval components.

13. Testing Strategy

The project includes automated tests using the pytest framework.

Tests are implemented for:

document ingestion functionality

API endpoint responses

retrieval pipeline behavior

These tests ensure that major system components function correctly and maintain expected behavior after updates.

14. Design Principles

The system architecture follows several design principles:

Modularity
Each pipeline stage is implemented as an independent module, allowing individual components to be developed and tested separately.

Scalability
Vector databases and embedding pipelines allow the system to scale to larger document collections.

Extensibility
The architecture allows easy replacement of models or components such as embedding models or generation models.

Traceability
Metadata associated with each vector ensures that generated answers can always reference their original sources.

15. Current Limitations

While the system demonstrates a functional multimodal RAG pipeline, several limitations remain:

The generation model currently relies primarily on textual context rather than a fully integrated vision-language model.

Image understanding is limited to embedding similarity rather than deep visual reasoning.

Retrieval quality depends on the chunking strategy used during ingestion.

OCR accuracy depends on the quality of input images.

The system currently uses a local vector database and may require scaling solutions for large production environments.

16. Future Improvements

Potential future improvements include:

Integration of advanced vision-language models such as LLaVA or GPT-4V.

Implementation of multimodal prompt formatting to improve visual grounding.

Advanced re-ranking algorithms for improved retrieval accuracy.

Distributed vector database support for large-scale deployments.

Improved evaluation metrics for multimodal retrieval performance.

17. Conclusion

This architecture demonstrates a complete multimodal RAG pipeline capable of ingesting complex documents, extracting multimodal information, performing semantic retrieval, and generating contextual responses through a REST API.

The system integrates document processing, embedding generation, vector search, and response generation within a modular architecture that supports future improvements and scalability.

The architecture provides a practical foundation for building intelligent document understanding systems capable of reasoning over multimodal information sources.