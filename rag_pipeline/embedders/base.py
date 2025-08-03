# rag_pipeline/embedders/base.py
from abc import ABC, abstractmethod

class BaseEmbedder(ABC):
    """Abstract base class for embedding models."""
    @abstractmethod
    def encode(self, text: str) -> list[float]:
        """Return embedding vector for the given text."""
        pass
