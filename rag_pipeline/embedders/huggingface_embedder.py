# rag_pipeline/embedders/huggingface_embedder.py
from sentence_transformers import SentenceTransformer
from .base import BaseEmbedder

class HuggingFaceEmbedder(BaseEmbedder):
    """Embedder using a HuggingFace SentenceTransformer model."""
    def __init__(self, model_name: str):
        self.model = SentenceTransformer(model_name)
    def encode(self, text: str) -> list[float]:
        return self.model.encode(text).tolist()
