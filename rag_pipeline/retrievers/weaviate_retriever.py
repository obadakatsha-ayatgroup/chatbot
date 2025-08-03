# rag_pipeline/retrievers/weaviate_retriever.py
import weaviate
from .base import BaseRetriever

class WeaviateRetriever(BaseRetriever):
    """Retriever that uses Weaviate for vector search."""
    def __init__(self, weaviate_url: str, api_key: str, index_name: str):
        self.client = weaviate.Client(
            url=weaviate_url,
            auth_client_secret=weaviate.auth.AuthApiKey(api_key=api_key)
        )
        self.index_name = index_name
    def retrieve(self, query: str, top_k: int=5) -> list[str]:
        # Use Weaviate semantic search (e.g. nearText) to get top_k chunks
        response = (self.client.query
                    .get(class_name=self.index_name, properties=["content"])
                    .with_near_text({"concepts": [query]})
                    .with_limit(top_k)
                    .do())
        # Extract the returned chunks
        results = [d["content"] for d in response["data"]["Get"][self.index_name]]
        return results
