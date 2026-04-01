# Shared package for embedding logic (Architectural demo)
import os

class EmbeddingService:
    def __init__(self, provider="mock"):
        self.provider = provider

    def get_embedding(self, text: str):
        # In a real system, this would call OpenAI or a local transformer
        # Example: return openai.Embedding.create(input=text, model="text-embedding-3-small")
        return [0.1] * 1536 # Mock embedding vector

    def calculate_similarity(self, v1: list, v2: list):
        # Cosine similarity logic
        return 0.95
