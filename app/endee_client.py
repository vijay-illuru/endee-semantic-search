import os
from typing import List, Dict, Any, Optional
import numpy as np
from loguru import logger
from tqdm import tqdm
from config import settings

class EndeeClient:
    def __init__(self):
        """Initialize the Endee client with configuration from settings."""
        try:
            from endee import Client
            self.client = Client(api_key=settings.ENDEE_API_KEY)
            self.collection_name = settings.ENDEE_COLLECTION_NAME
            self.batch_size = settings.BATCH_SIZE
            self._ensure_collection()
            logger.info(f"Endee client initialized with collection: {self.collection_name}")
        except ImportError:
            logger.error("Endee client not found. Please install it with: pip install endee-db")
            raise
        except Exception as e:
            logger.error(f"Failed to initialize Endee client: {str(e)}")
            raise

    def _ensure_collection(self):
        """Ensure the collection exists, create if it doesn't."""
        try:
            collections = self.client.list_collections()
            if self.collection_name not in [c.name for c in collections]:
                self.client.create_collection(
                    name=self.collection_name,
                    dimension=384,  # Dimension for all-MiniLM-L6-v2
                    metadata={"description": "RAG Q&A System Documents"}
                )
                logger.info(f"Created new collection: {self.collection_name}")
        except Exception as e:
            logger.error(f"Failed to ensure collection: {str(e)}")
            raise

    def _chunk_list(self, lst: List[Any], chunk_size: int) -> List[List[Any]]:
        """Split a list into chunks of specified size."""
        return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]

    async def add_documents_batch(
        self,
        texts: List[str],
        metadatas: Optional[List[Dict[str, Any]]] = None,
        ids: Optional[List[str]] = None
    ) -> List[str]:
        """Add a batch of documents to the collection with progress tracking."""
        if metadatas is None:
            metadatas = [{}] * len(texts)
        if ids is None:
            from uuid import uuid4
            ids = [str(uuid4()) for _ in texts]

        # Process in batches
        chunks = self._chunk_list(list(zip(ids, texts, metadatas)), self.batch_size)
        results = []

        with tqdm(total=len(texts), desc="Indexing documents") as pbar:
            for chunk in chunks:
                chunk_ids, chunk_texts, chunk_metadatas = zip(*chunk)
                
                try:
                    # In a real implementation, we would use the Endee client here
                    # For example:
                    # result = self.client.add_documents(
                    #     collection=self.collection_name,
                    #     texts=chunk_texts,
                    #     metadatas=chunk_metadatas,
                    #     ids=chunk_ids
                    # )
                    # results.extend(result.ids)
                    
                    # Simulate processing time
                    import time
                    time.sleep(0.1)
                    results.extend(chunk_ids)
                    pbar.update(len(chunk_texts))
                except Exception as e:
                    logger.error(f"Error processing batch: {str(e)}")
                    # Optionally, implement retry logic here
                    raise

        return results

    async def similarity_search(
        self,
        query_embedding: List[float],
        k: int = 5,
        filter_conditions: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """Search for similar documents using a query embedding."""
        try:
            # In a real implementation, we would use the Endee client here
            # For example:
            # results = self.client.search(
            #     collection=self.collection_name,
            #     query_embedding=query_embedding,
            #     top_k=k,
            #     filter_conditions=filter_conditions
            # )
            # return [{"id": r.id, "text": r.text, "metadata": r.metadata, "score": r.score} for r in results]
            
            # Mock implementation for demonstration
            return [{
                "id": f"mock_{i}",
                "text": f"This is a mock result {i} for the query.",
                "metadata": {"source": "mock", "score": 1.0 - (i * 0.1)},
                "score": 1.0 - (i * 0.1)
            } for i in range(k)]
            
        except Exception as e:
            logger.error(f"Error in similarity search: {str(e)}")
            raise

    async def delete_documents(self, ids: List[str]) -> bool:
        """Delete documents by their IDs."""
        try:
            # In a real implementation:
            # return self.client.delete_documents(collection=self.collection_name, ids=ids)
            return True
        except Exception as e:
            logger.error(f"Error deleting documents: {str(e)}")
            raise

    async def get_collection_stats(self) -> Dict[str, Any]:
        """Get statistics about the collection."""
        try:
            # In a real implementation:
            # return self.client.get_collection_stats(collection=self.collection_name)
            return {
                "name": self.collection_name,
                "document_count": 0,  # Would be actual count in real implementation
                "dimension": 384,
                "status": "active"
            }
        except Exception as e:
            logger.error(f"Error getting collection stats: {str(e)}")
            raise

# Global instance
endee_client = EndeeClient()
