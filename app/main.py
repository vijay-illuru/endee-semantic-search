import os
import time
from typing import List, Dict, Any, Optional
from fastapi import FastAPI, HTTPException, Depends, status, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer
import numpy as np
from loguru import logger
from prometheus_fastapi_instrumentator import Instrumentator

# Local imports
from config import settings
from auth import (
    Token, 
    User, 
    UserInDB, 
    authenticate_user, 
    create_access_token, 
    get_current_active_user,
    get_admin_user,
    ACCESS_TOKEN_EXPIRE_MINUTES
)
from endee_client import endee_client

# Initialize FastAPI
app = FastAPI(
    title="RAG Q&A System with Endee",
    description="A production-ready RAG-based Q&A system using Endee as vector database",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize the sentence transformer model
model = SentenceTransformer(settings.EMBEDDING_MODEL)

# Models
class Document(BaseModel):
    text: str
    metadata: Dict[str, Any] = Field(default_factory=dict)

class DocumentBatch(BaseModel):
    documents: List[Document]

class Query(BaseModel):
    text: str
    top_k: int = Field(5, ge=1, le=20)
    min_score: float = Field(0.5, ge=0.0, le=1.0)
    filter_conditions: Optional[Dict[str, Any]] = None

class SearchResult(BaseModel):
    document_id: str
    score: float
    text: str
    metadata: Dict[str, Any]

class QueryResponse(BaseModel):
    query: str
    results: List[SearchResult]
    processing_time_ms: float

# Authentication endpoints
@app.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

# Document endpoints
@app.post("/documents/", status_code=status.HTTP_201_CREATED)
async def ingest_document(
    document: Document,
    current_user: User = Depends(get_current_active_user)
):
    """
    Ingest a single document into the vector store
    """
    start_time = time.time()
    try:
        # Generate embedding for the document
        embedding = model.encode(document.text)
        
        # Store in Endee
        doc_id = await endee_client.add_documents_batch(
            texts=[document.text],
            metadatas=[document.metadata]
        )
        
        return {
            "status": "success",
            "document_id": doc_id[0],
            "processing_time_ms": (time.time() - start_time) * 1000
        }
    except Exception as e:
        logger.error(f"Error ingesting document: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/documents/batch/", status_code=status.HTTP_201_CREATED)
async def ingest_documents_batch(
    batch: DocumentBatch,
    current_user: User = Depends(get_current_active_user)
):
    """
    Ingest multiple documents in a batch
    """
    start_time = time.time()
    try:
        texts = [doc.text for doc in batch.documents]
        metadatas = [doc.metadata for doc in batch.documents]
        
        # Generate embeddings and store in Endee
        doc_ids = await endee_client.add_documents_batch(
            texts=texts,
            metadatas=metadatas
        )
        
        return {
            "status": "success",
            "document_ids": doc_ids,
            "count": len(doc_ids),
            "processing_time_ms": (time.time() - start_time) * 1000
        }
    except Exception as e:
        logger.error(f"Error in batch ingestion: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/search/", response_model=QueryResponse)
async def search_documents(
    query: Query,
    current_user: User = Depends(get_current_active_user)
):
    """
    Search for similar documents using semantic search
    """
    start_time = time.time()
    try:
        # Generate embedding for the query
        query_embedding = model.encode(query.text)
        
        # Search in Endee
        results = await endee_client.similar_search(
            query_embedding=query_embedding,
            k=query.top_k,
            filter_conditions=query.filter_conditions
        )
        
        # Filter by minimum score
        filtered_results = [
            r for r in results 
            if r['score'] >= query.min_score
        ]
        
        # Format results
        response = QueryResponse(
            query=query.text,
            results=[
                SearchResult(
                    document_id=result['id'],
                    score=result['score'],
                    text=result['text'],
                    metadata=result.get('metadata', {})
                )
                for result in filtered_results
            ],
            processing_time_ms=(time.time() - start_time) * 1000
        )
        
        return response
    except Exception as e:
        logger.error(f"Search error: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Admin endpoints
@app.get("/admin/stats")
async def get_stats(
    current_user: User = Depends(get_admin_user)
):
    """
    Get system statistics (admin only)
    """
    try:
        stats = await endee_client.get_collection_stats()
        return {
            "status": "success",
            "stats": stats,
            "system": {
                "model": settings.EMBEDDING_MODEL,
                "uptime_seconds": time.time() - app_start_time
            }
        }
    except Exception as e:
        logger.error(f"Error getting stats: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# Middleware for request timing
@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    response.headers["X-Process-Time"] = f"{process_time:.2f}ms"
    return response

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "version": settings.APP_VERSION,
        "timestamp": time.time()
    }

# Initialize monitoring
if settings.ENABLE_METRICS:
    logger.info("Enabling Prometheus metrics")
    Instrumentator().instrument(app).expose(app)

# Store app start time
app_start_time = time.time()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=settings.DEBUG,
        workers=4 if not settings.DEBUG else 1
    )
