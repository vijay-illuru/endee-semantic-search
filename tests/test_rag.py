import requests
import json

def test_rag_system():
    # Base URL of the FastAPI server
    BASE_URL = "http://localhost:8000"
    
    # Sample documents to ingest
    documents = [
        {
            "text": "The quick brown fox jumps over the lazy dog near the river bank.",
            "metadata": {"title": "Fox and Dog", "category": "animals"}
        },
        {
            "text": "Machine learning is a subset of artificial intelligence that provides systems the ability to automatically learn and improve from experience.",
            "metadata": {"title": "ML Introduction", "category": "technology"}
        },
        {
            "text": "The capital of France is Paris, known for its famous Eiffel Tower and rich history.",
            "metadata": {"title": "France Info", "category": "geography"}
        }
    ]
    
    print("=== Ingesting Sample Documents ===\n")
    for doc in documents:
        response = requests.post(f"{BASE_URL}/ingest", json=doc)
        print(f"Ingested document: {json.dumps(doc['metadata'], indent=2)}")
        print(f"Status: {response.status_code}\n")
    
    # Test queries
    test_queries = [
        "What can jump over a dog?",
        "What is machine learning?",
        "Tell me about Paris"
    ]
    
    print("\n=== Testing Queries ===\n")
    for query in test_queries:
        print(f"Query: {query}")
        response = requests.post(
            f"{BASE_URL}/query",
            json={"text": query, "top_k": 1}
        )
        
        if response.status_code == 200:
            result = response.json()
            print("Top result:")
            print(f"- Text: {result['results'][0]['text']}")
            print(f"- Score: {result['results'][0]['score']:.4f}")
            print(f"- Metadata: {json.dumps(result['results'][0]['metadata'], indent=4)}\n")
        else:
            print(f"Error: {response.status_code} - {response.text}\n")

if __name__ == "__main__":
    test_rag_system()
