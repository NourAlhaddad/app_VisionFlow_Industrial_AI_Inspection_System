from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="VISIONFLOW_", env_file=".env", extra="ignore")

    database_url: str = "sqlite:///./data/visionflow.db"
    storage_dir: Path = Path("./data/images")
    camera_index: int = 0
    camera_width: int = 1280
    camera_height: int = 720
    detection_confidence: float = 0.25
    ollama_url: str = "http://localhost:11434"
    ollama_model: str = "llava"
    external_api_url: str = ""
    external_api_key: str = ""
    demo_mode: bool = True


@lru_cache
def get_settings() -> Settings:
    settings = Settings()
    settings.storage_dir.mkdir(parents=True, exist_ok=True)
    return settings
