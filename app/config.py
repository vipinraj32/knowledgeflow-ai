import os
from dotenv import load_dotenv


load_dotenv()

class Settings:
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY")
    ANTHROPIC_FALLBACK_API_KEY: str = os.getenv("ANTHROPIC_FALLBACK_API_KEY")
    QDRANT_API_KEY: str = os.getenv("QDRANT_API_KEY")
    QDRANT_CLUSTER_ENDPOINT: str = os.getenv("QDRANT_CLUSTER_ENDPOINT")
    QDRANT_COLLECTION_NAME: str = os.getenv("QDRANT_COLLECTION_NAME", "knowledgeflow")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY")

settings = Settings()