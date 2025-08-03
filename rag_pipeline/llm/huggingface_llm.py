# rag_pipeline/llm/huggingface_llm.py
from transformers import pipeline
from .base import BaseLLM

class HuggingFaceLLM(BaseLLM):
    """LLM using a HuggingFace Transformers model (e.g. GPT-2, Llama, etc.)."""
    def __init__(self, model_name: str, device: str = 'cpu'):
        self.model_name = model_name
        self.generator = pipeline("text-generation", model=model_name, device=device)
    def generate(self, prompt: str) -> str:
        output = self.generator(prompt, max_length=256)
        return output[0]['generated_text']
