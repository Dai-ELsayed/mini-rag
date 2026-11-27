# Mini-RAG — Retrieval-Augmented Generation System

A minimal implementation of a Retrieval-Augmented Generation (RAG) system for document-based question answering.

This project is based on an existing Mini-RAG implementation and is being extended through hands-on development, code analysis, debugging, and architectural improvements.

The goal is to understand and develop an end-to-end RAG application, from document ingestion and processing to vector storage, semantic retrieval, and LLM-powered answer generation.

---

## Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Technologies](#technologies)
- [Implemented Features](#implemented-features)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Database Setup](#database-setup)
- [Environment Configuration](#environment-configuration)
- [Running the Application](#running-the-application)
- [API Testing](#api-testing)
- [RAG Workflow](#rag-workflow)
- [Development and Improvements](#development-and-improvements)
- [Known Issues and Future Improvements](#known-issues-and-future-improvements)

---

## Overview

Mini-RAG is a FastAPI-based application that allows users to upload documents, process their content, store document chunks and embeddings, retrieve semantically relevant information, and generate context-aware answers using Large Language Models.

The application follows a modular architecture that separates:

- API routes and request handling.
- Business logic and controllers.
- Database models and data persistence.
- Document processing and chunking.
- Embedding generation.
- Vector database operations.
- LLM integration and answer generation.

## Architecture

The application consists of the following main components:

### 1. Backend API

Built with FastAPI to expose endpoints for document management, processing, semantic search, and question answering.

### 2. Document Processing

Handles uploaded files through a processing pipeline:

- File validation and reading.
- Document loading using supported loaders.
- Splitting document content into smaller chunks.
- Preparing chunks for storage and retrieval.

### 3. MongoDB

Used for storing application metadata and structured information, including:

- Projects.
- Uploaded assets and their metadata.
- Data chunks and their associated references.

### 4. Vector Database

Qdrant is used for vector storage and similarity search.

Each vector point contains:
- A unique identifier.
- An embedding vector.
- A payload containing the original text and associated metadata.

### 5. Embedding Model

Cohere is integrated for generating embeddings from document chunks and user queries.

### 6. LLM Integration

Groq is integrated as the generation provider to generate answers based on retrieved context.

---

## Technologies

| Category | Technologies |
|---|---|
| Language | Python 3.8+ |
| Backend | FastAPI, Uvicorn |
| Data Validation | Pydantic |
| Database | MongoDB |
| MongoDB Driver | Motor, PyMongo |
| Vector Database | Qdrant |
| Embeddings | Cohere |
| LLM Provider | Groq |
| RAG Framework | LangChain |
| API Testing | Postman |
| Containerization | Docker, Docker Compose |
| Version Control | Git, GitHub |

---

## Implemented Features

### 1. Project and Database Management

- MongoDB integration using Motor.
- Database collection initialization.
- Project model and collection management.
- MongoDB indexes for data organization and efficient lookups.
- Asset and DataChunk data models.
- Relationships between projects, uploaded assets, and document chunks.

### 2. Document Upload and Processing

Implemented a document ingestion pipeline that:

1. Receives uploaded files through FastAPI endpoints.
2. Validates and reads the uploaded files.
3. Processes document content using supported document loaders.
4. Splits content into smaller chunks.
5. Converts processed content into structured DataChunk objects.
6. Stores asset metadata in MongoDB.
7. Prepares document chunks for subsequent vector indexing.

### 3. Vector Database Factory

Implemented and explored a modular Vector Database Factory responsible for initializing and managing vector database instances.

The implementation includes:

- Vector database initialization.
- Database path management.
- Qdrant integration.
- Configurable vector similarity distance methods.

### 4. Semantic Search

Implemented semantic search using vector embeddings.

The workflow includes:

1. Receiving a search query.
2. Generating its embedding using Cohere.
3. Searching the Qdrant collection for similar vectors.
4. Retrieving the most relevant document chunks.
5. Returning the retrieved information for downstream RAG operations.

### 5. RAG Question Answering — Augmented Answers

Implemented the Augmented Answers functionality.

The main workflow includes:

1. Receiving a user's question.
2. Retrieving relevant document chunks through semantic search.
3. Preparing the retrieved context.
4. Constructing a prompt containing the question and relevant context.
5. Sending the prompt to the LLM generation provider.
6. Returning the generated answer and associated prompt information.

The `NLPController` coordinates the retrieval and generation stages.

The implementation also handles the case where no relevant documents are retrieved.

---

## Project Structure

The application follows a modular structure:

```text
mini-rag/
│
├── src/
│   ├── main.py
│   ├── routes/
│   │
│   ├── controllers/
│   │
│   ├── models/
│   │   └── db_schemes/
│   │
│   ├── helpers/
│   │
│   └── ...
│
├── assets/
│   ├── database/
│   └── ...
│
├── docker/
│   └── docker.compose.yml
│
├── requirements.txt
├── .env.example
├── .env
└── README.md
```

*Note: This represents the main architectural components; additional modules and files exist in the repository.*

---

## Requirements

- Python 3.8 or later.
- MiniConda or Anaconda.
- Docker Desktop with WSL2 integration (when using the Docker-based MongoDB setup).
- MongoDB.
- API credentials for the configured embedding and generation providers.

### Install Python using MiniConda

1. Download and install MiniConda from [the official documentation](https://docs.anaconda.com/free/miniconda/).

2. Create the environment:

```bash
conda create -n mini-rag-env python=3.8
```

3. Activate it:

```bash
conda activate mini-rag-env
```

### Optional: Improve terminal readability

```bash
export PS1="\[\033[01;32m\]\u@\h:\w\n\[\033[00m\]\\$ "
```

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd mini-rag
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

Configure the required environment variables in `.env`, including the credentials and settings required by the configured providers and databases.

Do not commit your `.env` file or expose API keys.

---

## Database Setup

### MongoDB with Docker Compose

The project includes a Docker Compose configuration for running MongoDB.

Navigate to the Docker directory:

```bash
cd docker
```

Start the MongoDB container:

```bash
docker compose -f docker.compose.yml up -d
```

MongoDB is configured to expose port `27007` on the host, mapped to port `27017` inside the container.

The database uses persistent storage through a Docker volume.

Check running containers:

```bash
docker ps
```

Return to the project directory before starting the API:

```bash
cd ..
```

### Vector Database

Qdrant is integrated as the vector database for storing embeddings and performing similarity searches.

The collection configuration includes:

- Vector dimensions compatible with the selected embedding model.
- A configurable similarity distance method.
- Text and metadata stored in point payloads.

---

## Running the Application

Navigate to the source directory:

```bash
cd src
```

Start the FastAPI server:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 5000
```

The application runs at:

```text
http://localhost:5000
```

FastAPI interactive documentation:

```text
http://localhost:5000/docs
```

---

## API Testing

The project includes a Postman collection:

[Download the Postman Collection](assets/mini-rag-app.postman_collection.json)

Import the collection into Postman and configure the API base URL:

```text
http://localhost:5000
```

Use the collection to test the available endpoints, including document upload, processing, semantic search, and RAG question answering.

---

## RAG Workflow

The overall RAG pipeline follows these stages:

```text
             DOCUMENT INGESTION
                     |
                     v
              File Upload API
                     |
                     v
              File Validation
                     |
                     v
              Document Loading
                     |
                     v
              Text Chunking
                     |
                     v
          +----------+-----------+
          |                      |
          v                      v
      MongoDB              Embedding Model
   (Asset Metadata)          (Cohere)
                                 |
                                 v
                           Vector Storage
                              (Qdrant)


             QUESTION ANSWERING
                     |
                     v
               User Question
                     |
                     v
             Query Embedding
                     |
                     v
               Semantic Search
                     |
                     v
              Retrieve Relevant
                 Documents
                     |
                     v
                Prompt Building
                     |
                     v
              LLM Generation
                  (Groq)
                     |
                     v
               Generated Answer
```

---


## Project Goal

The main objective is to develop a deeper understanding of how an end-to-end RAG application works, while improving the existing implementation through practical engineering work.

This includes backend development, database management, document processing, vector search, LLM integration, debugging, and continuous code improvement.
