from pathlib import Path
from typing import List
import json

from pydantic_settings import BaseSettings
from dotenv import load_dotenv

_ENV_PATH = Path(__file__).resolve().parents[2] / ".env" 
load_dotenv(_ENV_PATH)

class Settings(BaseSettings):
    app_name: str
    app_version: str
    debug: bool
    api_prefix: str
    database_url: str
    environment: str
    log_level: str = "INFO"
    cors_origins: str = '["*"]'  # JSON string of allowed origins
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Parse CORS origins from JSON string."""
        try:
            return json.loads(self.cors_origins)
        except (json.JSONDecodeError, TypeError):
            return ["*"]

    class Config:
        extra = "allow"


def get_settings() -> Settings:
    return Settings()

settings = get_settings()