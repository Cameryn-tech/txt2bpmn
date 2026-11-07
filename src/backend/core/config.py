from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path

_PROJECT_ROOT = Path(__file__).resolve().parents[3]
_ENV_FILE = _PROJECT_ROOT / ".env"

class Settings(BaseSettings):

    # ZvenoAI
    zvenoai_api_key: str
    zvenoai_base_url: str = "https://api.zveno.ai/v1"

    # LLM
    llm_models: list[str] = [
        "cohere/north-mini-code:free",
        "nvidia/nemotron-3.5-super-vl:free",
        "xingchen-agi/xing4.0-29b-a4b:free",
        "nvidia/nemotron-3-ultra-550b-a55b:free"
    ]
    llm_timeout: float = 30.0
    llm_temperature: float = 0.2

    # Логирование
    log_level: str

    model_config = SettingsConfigDict(
        env_file=_ENV_FILE,
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings = Settings()