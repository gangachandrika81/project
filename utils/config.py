import os
from dotenv import load_dotenv

load_dotenv()

class Settings:

    GROQ_API_KEY = os.getenv("sk_mssdgS7xxeV4G2iGFstb0WGdyb3FYWwY1iNsWLShjcd5js1rkvAza")

    MODEL_NAME = "llama-3.3-70b-versatile"

    EMBEDDING_MODEL = "BAAI/bge-small-en-v1.5"

    CHUNK_SIZE = 800

    CHUNK_OVERLAP = 150