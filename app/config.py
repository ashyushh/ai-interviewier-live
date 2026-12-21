from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env", extra="ignore")

    groq_api_key: str = ""
    groq_model: str = "llama-3.3-70b-versatile"
    groq_base_url: str = "https://api.groq.com/openai/v1"
    beyond_presence_api_key: str = ""
    beyond_presence_api_url: str = ""
    max_upload_mb: int = 5
    resume_char_budget: int = 12000
    retention_days: int = 30
    database_url: str = f"sqlite:///{(BASE_DIR / 'ai_interviewer.db').as_posix()}"


settings = Settings()
