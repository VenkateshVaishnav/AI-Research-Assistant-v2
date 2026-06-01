# AI Research Assistant v2

An end-to-end AI-powered Research Assistant built using FastAPI, Streamlit, LangGraph, ChromaDB, Ollama, MLflow, and Docker.

The application enables users to upload documents, ingest URLs, perform Retrieval-Augmented Generation (RAG), and receive context-aware answers generated through a multi-agent workflow.

## Project Highlights

* Multi-Agent AI Workflow using LangGraph
* Retrieval-Augmented Generation (RAG)
* ChromaDB Vector Database
* Local LLM Inference with Ollama
* MLflow Experiment Tracking
* FastAPI Backend
* Streamlit Frontend
* Dockerized Deployment
* PDF & URL Knowledge Ingestion


---

## Features

### Document Intelligence

* PDF Upload & Processing
* Web URL Ingestion
* Automatic Document Chunking
* Semantic Embedding Generation
* Vector Search using ChromaDB

### Multi-Agent Research Workflow

Built using LangGraph with specialized agents:

* Planner Agent
* Retriever Agent
* Analyst Agent
* Critic Agent

Workflow:

```text
User Query
    │
    ▼
Planner
    │
    ▼
Retriever
    │
    ▼
Analyst
    │
    ▼
Critic
    │
    ▼
Final Answer
```

### Retrieval-Augmented Generation (RAG)

* Context Retrieval
* Semantic Search
* Citation Support
* Knowledge Grounding

### LLM Integration

* Ollama Local Models
* TinyLlama
* Phi
* Mistral
* Llama Models

### Experiment Tracking

Integrated with MLflow for:

* Query Tracking
* Latency Monitoring
* Retrieval Metrics
* Confidence Scores
* Experiment Logging

### User Interface

* Streamlit Frontend
* FastAPI Backend
* Interactive Swagger Documentation

### Deployment Ready

* Docker Support
* Docker Compose
* Environment-Based Configuration

---

# Tech Stack

## Backend

* FastAPI
* Uvicorn
* Pydantic

## AI & LLM

* Ollama
* LangChain
* LangGraph

## RAG

* ChromaDB
* Sentence Transformers
* HuggingFace Embeddings

## Frontend

* Streamlit

## Tracking

* MLflow

## Utilities

* Loguru
* Requests
* HTTPX

## Deployment

* Docker
* Docker Compose

---

# Project Structure

```text
AI-Research-Assistant-v2/

├── app/
│
├── api/
│   ├── routes.py
│   └── schemas.py
│
├── graph/
│   ├── state.py
│   ├── workflow.py
│   └── agents.py
│
├── rag/
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   └── retriever.py
│
├── services/
│   ├── llm.py
│   ├── memory.py
│   ├── evaluator.py
│   └── mlflow_tracker.py
│
├── frontend/
│   └── streamlit_app.py
│
├── data/
├── vectorstore/
├── tests/
│
├── main.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# Architecture

```text
                ┌──────────────────┐
                │    Streamlit     │
                └────────┬─────────┘
                         │
                         ▼
                ┌──────────────────┐
                │     FastAPI      │
                └────────┬─────────┘
                         │
                         ▼
                ┌──────────────────┐
                │    LangGraph     │
                └────────┬─────────┘
                         │
         ┌───────────────┼───────────────┐
         ▼               ▼               ▼
     Planner        Retriever       Analyst
                                         │
                                         ▼
                                      Critic
                                         │
                                         ▼
                                Final Response
                                         │
                                         ▼
                           ChromaDB + Ollama
                                         │
                                         ▼
                                     MLflow
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/AI-Research-Assistant-v2.git

cd AI-Research-Assistant-v2
```

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama:

https://ollama.com

Pull a model:

```bash
ollama pull tinyllama
```

or

```bash
ollama pull phi
```

Start Ollama:

```bash
ollama serve
```

---

# MLflow Setup

Start MLflow server:

```bash
mlflow server --host 0.0.0.0 --port 5000
```

Open:

```text
http://localhost:5000
```

---

# Running the Application

## Backend

```bash
python main.py
```

Backend:

```text
http://localhost:8000
```

Swagger:

```text
http://localhost:8000/docs
```

## Frontend

```bash
streamlit run app/frontend/streamlit_app.py
```

Frontend:

```text
http://localhost:8501
```

---

# Docker Deployment

Build and start:

```bash
docker compose up --build
```

Stop:

```bash
docker compose down
```

Backend:

```text
http://localhost:8000
```

Frontend:

```text
http://localhost:8501
```

---

# API Endpoints

## Health Check

```http
GET /health
```

## Upload PDF

```http
POST /api/upload
```

## Upload URL

```http
POST /api/url
```

## Query Assistant

```http
POST /api/query
```

---

# Future Improvements

* Redis Memory Layer
* Multi-Document Research
* Agent Memory
* Source Ranking
* Hybrid Search
* Evaluation Dashboard
* Authentication
* Role-Based Access Control
* Cloud Deployment
* CI/CD Pipeline

---

# Author

Venkatesh Vaishnav

AI Engineer | Generative AI | LangGraph | RAG Systems | LLM Applications

---

# License

MIT License
