# 🚀 RAG Q&A System with Endee

A production-ready Retrieval-Augmented Generation (RAG) based Question Answering system that leverages Endee as a high-performance vector database for semantic search and retrieval.

## 🌟 Features

- **End-to-End RAG Pipeline**: Complete implementation from document ingestion to response generation
- **Endee Integration**: Seamless integration with Endee's vector database
- **Production-Ready**: Includes authentication, monitoring, and error handling
- **Batch Processing**: Efficient handling of large document collections
- **Semantic Search**: Advanced vector similarity search capabilities
- **RESTful API**: Well-documented endpoints with OpenAPI support
- **Monitoring**: Built-in Prometheus metrics and health checks
- **Secure**: JWT-based authentication and role-based access control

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
    G --> H[Return Results]
    
    subgraph Monitoring
    I[Prometheus Metrics]
    J[Health Checks]
    K[Request Logging]
    end
    
    B --> Monitoring
```

## 🛠️ Prerequisites

- Python 3.8+
- pip (Python package manager)
- Endee account and API key
- (Optional) Docker and Docker Compose for containerized deployment

## 🚀 Quick Start

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/rag-qa-endee.git
cd rag-qa-endee
```

### 2. Set Up Environment

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

### 3. Configuration

Edit the `.env` file with your settings:

```env
# Application
DEBUG=true
HOST=0.0.0.0
PORT=8000

# Security
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Endee
ENDEE_API_KEY=your-endee-api-key
ENDEE_COLLECTION_NAME=rag_documents

# Model
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Batch Processing
BATCH_SIZE=100

# Monitoring
ENABLE_METRICS=true
```

### 4. Run the Application

```bash
# Development mode with auto-reload
uvicorn main:app --reload

# Production mode with multiple workers
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

The API will be available at `http://localhost:8000`

## 📚 API Documentation

Once the server is running, access the interactive API documentation:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🔐 Authentication

The API uses JWT for authentication. To get started:

1. Obtain an access token:
   ```bash
   curl -X POST "http://localhost:8000/token" \
        -H "Content-Type: application/x-www-form-urlencoded" \
        -d "username=admin&password=adminpassword"
   ```

2. Use the token in subsequent requests:
   ```bash
   curl -X GET "http://localhost:8000/admin/stats" \
        -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
   ```

## 🏗️ Project Structure

```
rag-qa-endee/
├── .env.example           # Example environment variables
├── requirements.txt       # Python dependencies
├── main.py               # Main FastAPI application
├── config.py             # Application configuration
├── auth.py               # Authentication utilities
├── endee_client.py       # Endee client wrapper
├── test_rag.py           # Test script
└── README.md             # This file
```

## 🧪 Testing

Run the test script to verify the installation:

```bash
python test_rag.py
```

## 📈 Monitoring

When `ENABLE_METRICS=true` (default), the following endpoints are available:

- Metrics: `http://localhost:8000/metrics`
- Health Check: `http://localhost:8000/health`

## 🚀 Deployment

### Docker

1. Build the Docker image:
   ```bash
   docker build -t rag-qa-endee .
   ```

2. Run the container:
   ```bash
   docker run -p 8000:8000 --env-file .env rag-qa-endee
   ```

### Kubernetes

Example deployment configuration is provided in the `kubernetes/` directory.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

## 📧 Contact

Your Name - [@your_twitter](https://twitter.com/your_twitter) - your.email@example.com

Project Link: [https://github.com/yourusername/rag-qa-endee](https://github.com/yourusername/rag-qa-endee)
