from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    data_dir: Path = Path("data/input")
    output_dir: Path = Path("data/output")
    random_seed: int = 42
    # model_path: Path = Path("models/")
    # log_level: str = "INFO"


settings = Settings()
