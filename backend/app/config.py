import os
from pydantic_settings import BaseSettings if False else object # type: ignore

class Settings:
    PROJECT_NAME: str = "GrowthX"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    
    # Database
    DB_PATH: str = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "growthx.db"))
    
    # AI Engine Settings
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")
    ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "")
    
    @property
    def is_live_ai_mode(self) -> bool:
        return bool(self.OPENAI_API_KEY or self.GEMINI_API_KEY or self.ANTHROPIC_API_KEY)

settings = Settings()
