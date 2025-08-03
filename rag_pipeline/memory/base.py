# rag_pipeline/memory/base.py
from abc import ABC, abstractmethod

class BaseMemory(ABC):
    """Interface for storing/retrieving user chat history."""
    @abstractmethod
    def add_message(self, user_id: str, role: str, text: str):
        """Save a message (user or assistant) to the user’s history."""
        pass
    @abstractmethod
    def get_history(self, user_id: str) -> str:
        """Retrieve combined chat history for the user."""
        pass
