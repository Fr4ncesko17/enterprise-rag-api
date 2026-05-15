# Enterprise RAG API

Enterprise-ready Retrieval-Augmented Generation (RAG) backend built with FastAPI, LangChain, LangGraph, ChromaDB, and Gemini.

Designed as a scalable internal knowledge assistant for B2B companies.

## Business Problem

Companies store critical information across:
- PDFs
- SOPs
- Internal documentation
- Contracts
- Technical manuals
- Operational processes

Employees waste time searching for information or depending on specific people.

This project solves:
- Knowledge retrieval
- Internal documentation search
- Operational efficiency
- AI-powered internal support
- Faster onboarding

## Architecture

1. Document Upload
2. PDF Parsing
3. Intelligent Chunking
4. Embedding Generation
5. Vector Storage (ChromaDB)
6. Semantic Retrieval
7. Context Construction
8. Gemini LLM Response
9. Structured Response
10. LangGraph Workflow Orchestration

## Tech Stack

### Backend
- Python
- FastAPI

### AI / RAG
- LangChain
- LangGraph
- Gemini API

### Vector Database
- ChromaDB

### Embeddings
- Sentence Transformers
- all-MiniLM-L6-v2

### Document Processing
- PyPDF

### Infrastructure
- Git
- GitHub

## Features

- PDF Upload API
- Automatic Text Extraction
- Intelligent Chunking
- Embedding Generation
- Vector Search
- Semantic Retrieval
- RAG Responses
- Source Attribution
- LangGraph Workflow
- Multi-document Search

## LangGraph Workflow

The project uses LangGraph to orchestrate the RAG pipeline.

Workflow:
1. Analyze Query
2. Retrieve Context
3. Evaluate Confidence
4. Generate Response
5. Return Structured Output

This simulates enterprise AI orchestration patterns used in modern AI systems.

## Future Improvements

- Hybrid Search (Semantic + Keyword)
- Metadata Filtering Improvements
- Re-ranking
- Multi-tenant Workspace Isolation
- PostgreSQL Metadata Storage
- Authentication & RBAC
- Docker Deployment
- Async Processing Pipelines
- Background Workers
- Observability & Monitoring
- Streaming Responses
- Production-ready Logging

## Installation

### Clone Repository

```bash
git clone YOUR_REPO
cd enterprise-rag-api

python3.14 -m venv venv
source venv/bin/activate

pip install -r requirements.txt

Create .env
GOOGLE_API_KEY=your_api_key

Run Server
python -m uvicorn app.main:app --reload


---

# Endpoints

```md
## API Endpoints

### Upload Document

POST `/documents/upload`

### Search Documents

GET `/documents/search`

### Ask Questions

POST `/rag/ask`