# Multi-Modal RAG Document QA System
## Overview

This project implements a Multi-Modal Retrieval-Augmented Generation (RAG) system to answer questions from complex real-world documents such as IMF Article IV reports.
The system retrieves relevant content from the document and generates context-grounded, citation-backed answers using a Large Language Model.

The pipeline is designed to handle textual content, tables, and visual elements, with a modular architecture that supports future extensions such as OCR and vision-based reasoning.

## Key Features

- Document ingestion from PDF files

- Semantic chunking and embedding

- Vector-based retrieval using FAISS

- Question answering using Groq LLMs

- Evidence-backed answers with transparent citations
  
- Multi-modal awareness (text, tables, images)

## System Architecture
<img width="948" height="632" alt="image" src="https://github.com/user-attachments/assets/99e08523-67a0-4dd8-a414-1f48c6cbbdde" />


## Multi-Modal Handling
### Text

Narrative content is extracted page-by-page from the PDF, cleaned, and chunked for semantic retrieval.

### Tables

Tables are explicitly detected using heuristic rules such as keyword presence and numeric density.
Table content is embedded as semantic text blocks, allowing retrieval, grounded answer generation, and transparent citation.

Tables are not converted to structured dataframes in the MVP, as semantic retrieval is sufficient for document question answering.

### Images and Graphs

Visual elements such as figures and charts are identified at the page level.
OCR and vision-based parsing are designed as future extensions and are not enabled in the MVP.

## Technology Stack

- Python

- pypdf

- Sentence-Transformers

- FAISS

- Groq API

- Streamlit

## How to Run
- Install dependencies
- pip install -r requirements.txt

- Set environment variables

- Create a .env file:

- GROQ_API_KEY=your_groq_api_key

### Run the ingestion pipeline
- python app/components/document_parser.py
- python app/components/chunker.py
- python app/components/embedding.py

### Launch the application
- streamlit run app/application.py

### Example Questions

- What are the key risks to Qatar’s economy?

- What is the medium-term economic outlook for Qatar?

- What role does LNG expansion play in economic growth?

- What climate-related risks are highlighted in the report?

- All answers are generated strictly from retrieved document chunks and include supporting evidence.

  # Screenshots
  <img width="1892" height="868" alt="image" src="https://github.com/user-attachments/assets/b9d55efa-e523-46b5-b132-d1c7bf1254bf" />

