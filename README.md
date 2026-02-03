# 🚀 RAG Q&A System with Endee

A **production-ready Retrieval-Augmented Generation (RAG) Question Answering system** built using **FastAPI** and **Endee** as a high-performance vector database.
The system supports **JWT-based authentication**, **semantic search**, **LLM-powered answer generation**, and **Prometheus-compatible monitoring**, making it suitable for real-world, scalable deployments.

---

## 🌟 Features

### 🔗 End-to-End RAG Pipeline

* Document ingestion and preprocessing
* Text chunking and embedding generation
* Semantic retrieval using vector similarity
* LLM-based grounded answer generation

### 🧠 Endee Vector Database Integration

* High-performance vector storage
* Cosine similarity–based similarity search
* Collection-based vector management

### 🔐 Production-Ready Backend

* JWT-based authentication
* Role-based access control
* Centralized configuration management
* Structured error handling

### ⚡ Batch Processing

* Efficient embedding generation for large document sets
* Configurable batch size

### 🌐 RESTful API

* Built with FastAPI
* OpenAPI / Swagger documentation
* Clean and scalable endpoint design

### 📈 Monitoring & Observability

* Prometheus-compatible metrics
* Health check endpoint
* Request logging and performance tracking

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[Client] -->|HTTP Request| B[FastAPI Server]
    B --> C{Authentication}
    C -->|Valid Token| D[Process Request]

    D -->|Ingest| E[Document Processing]
    D -->|Query| F[Vector Search]

    E --> G[Endee Vector DB]
    F --> G

    G --> H[Top-K Documents]
    H --> I[LLM Answer Generation]
    I --> A

    subgraph Monitoring
        M[Prometheus Metrics]
        N[Health Checks]
        O[Request Logging]
    end

    B --> Monitoring
```

---

## 🧠 RAG Pipeline Overview

### 1️⃣ Document Ingestion

* Input documents are split into fixed-size chunks
* Each chunk is embedded using a sentence-transformer model
* Embeddings are stored in Endee as vectors

### 2️⃣ Retrieval

* User queries are embedded using the same model
* Endee performs cosine similarity search
* Top-K relevant document chunks are retrieved

### 3️⃣ Generation

* Retrieved chunks are injected into a structured prompt
* A language model generates a grounded response
* Final answer is returned to the client

---

## 🛠️ Prerequisites

* Python **3.9+**
* `pip`
* Endee API key
* LLM provider (OpenAI / HuggingFace compatible)

---

## 🚀 Quick Start

### Clone the Repository

```bash
git clone https://github.com/vijay-illuru/endee-semantic-search
cd rag-qa-endee
```

### Environment Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
```

---

## ⚙️ Configuration

```env
# Application
DEBUG=true
HOST=0.0.0.0
PORT=8000

# Security
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Endee
ENDEE_API_KEY=your-endee-api-key
ENDEE_COLLECTION_NAME=rag_documents
ENDEE_DISTANCE_METRIC=cosine

# Embeddings
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Batch Processing
BATCH_SIZE=100

# Monitoring
ENABLE_METRICS=true
```

---

## ▶️ Running the Application

```bash
uvicorn main:app --reload
```

Application runs at:

```
http://localhost:8000
```

---

## 📚 API Documentation

* **Swagger UI:** `http://localhost:8000/docs`
* **ReDoc:** `http://localhost:8000/redoc`

---

## 🔐 Authentication

JWT-based authentication is used.

### Obtain Access Token

```bash
curl -X POST "http://localhost:8000/token" \\
  -H "Content-Type: application/x-www-form-urlencoded" \\
  -d "username=admin&password=adminpassword"
```

⚠️ **Demo credentials only.**
Use hashed and salted credentials in production.

### Authorized Request Example

```bash
curl -X GET "http://localhost:8000/admin/stats" \\
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 🗂️ Project Structure

```text
rag-qa-endee/
├── .env.example
├── requirements.txt
├── main.py
├── config.py
├── auth.py
├── endee_client.py
├── test_rag.py
└── README.md
```

---

## 🧪 Testing

```bash
python test_rag.py
```

---

## 📈 Monitoring

Monitoring is enabled when `ENABLE_METRICS=true`.

* **Metrics endpoint:** `/metrics`
* **Health check:** `/health`

### Collected Metrics

* Request count
* Request latency
* Vector search duration
* Error rate

---

## 📊 Evaluation & Future Improvements

* Retrieval precision and recall evaluation
* RAGAS-based evaluation
* Hallucination detection
* Rate limiting and response caching
* Multi-LLM provider support

---

## 🚧 Limitations

* LLM provider must be configured externally
* No built-in rate limiting
* Evaluation metrics are not automated

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

---
