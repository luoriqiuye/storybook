from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from .env file"""
    # API Configuration
    openai_api_key: str
    openai_base_url: Optional[str] = None
    model_name: str = "deepseek-chat"
    
    # Application Configuration
    book_output_dir: str = "data/outputs"
    registry_file: str = "data/outputs/registries/book_001.registry.json"
    prompts_file: str = "data/outputs/prompts/book_001.prompts.jsonl"
    
    # Logging
    log_level: str = "INFO"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


settings = Settings()
