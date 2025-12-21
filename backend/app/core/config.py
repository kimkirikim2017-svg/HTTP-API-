from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application configuration read from environment variables."""

    app_name: str = "Hackathon API"
    database_url: str = Field(
        "postgresql+psycopg2://postgres:postgres@db:5432/hackathon",
        env="DATABASE_URL",
    )
    frontend_origin: str = Field(
        "http://localhost:5173",
        env="FRONTEND_ORIGIN",
        description="Frontend origin для CORS. Используйте '*' для разрешения всех origins",
    )
    log_level: str = Field("INFO", env="LOG_LEVEL")

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
        extra="ignore",
    )


settings = Settings()

