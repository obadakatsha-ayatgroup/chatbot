# rag_pipeline/llm/base.py
from abc import ABC, abstractmethod

class BaseLLM(ABC):
    """Abstract base class for all LLMs. Concrete subclasses wrap specific models."""
    @abstractmethod
    def generate(self, prompt: str) -> str:
        """Generate a text response for the given prompt."""
        pass
