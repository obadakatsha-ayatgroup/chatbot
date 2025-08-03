# rag_pipeline/memory/weaviate_memory.py
import weaviate
from .base import BaseMemory

class WeaviateMemory(BaseMemory):
    """Example: Store chat messages in Weaviate as memory."""
    def __init__(self, weaviate_url: str, api_key: str):
        self.client = weaviate.Client(
            url=weaviate_url,
            auth_client_secret=weaviate.auth.AuthApiKey(api_key=api_key)
        )
        # Ensure a class "ChatHistory" exists in Weaviate schema.
    def add_message(self, user_id: str, role: str, text: str):
        # Add the message to Weaviate under ChatHistory with user_id
        obj = {
            "user_id": user_id,
            "role": role,
            "text": text
        }
        self.client.data_object.create(obj, class_name="ChatHistory")
    def get_history(self, user_id: str) -> str:
        # Query Weaviate for all messages by this user, order by timestamp.
        query = (self.client.query.get("ChatHistory", ["role", "text"])
                 .with_where({"path": ["user_id"], "operator": "Equal", "valueString": user_id})
                 .with_additional(['id', 'certainty'])
                 .do())
        msgs = query["data"]["Get"]["ChatHistory"]
        # Combine into a single string (role: text)
        history = "\n".join(f"{m['role']}: {m['text']}" for m in msgs)
        return history
