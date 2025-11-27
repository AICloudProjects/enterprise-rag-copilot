# app/config.py

from pydantic import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "Azure RAG Copilot Backend"
    VERSION: str = "1.0.0"

settings = Settings()
