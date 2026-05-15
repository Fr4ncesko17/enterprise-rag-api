from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    PROJECT_NAME = "Enterprise RAG API"
    VERSION = "1.0.0"

    GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

settings = Settings()