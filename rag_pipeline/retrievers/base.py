# rag_pipeline/retrievers/base.py
from abc import ABC, abstractmethod

class BaseRetriever(ABC):
    """Abstract base class for retrieval components."""
    @abstractmethod
    def retrieve(self, query: str, top_k: int) -> list[str]:
        """Return the top_k relevant chunks given a query."""
        pass
