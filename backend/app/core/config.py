from functools import lru_cache
from typing import Literal

from pydantic import AnyHttpUrl, Field, computed_field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    project_name: str = "Dark Web Intelligence Platform"
    api_version: str = "0.1.0"
    api_v1_prefix: str = "/api/v1"
    environment: Literal["local", "development", "staging", "production"] = "local"
    log_level: str = "INFO"
    enable_docs: bool = True

    postgres_host: str = "localhost"
    postgres_port: int = 5433
    postgres_user: str = "postgres" 
    postgres_password: str = "simple"
    postgres_db: str = "dwip"
    database_url: str | None = None
    redis_url: str = "redis://localhost:6379/0"
    neo4j_uri: str = "bolt://localhost:7687"
    neo4j_user: str = "neo4j"
    neo4j_password: str = "dwip-neo4j"
    jwt_secret_key: str = "change-me-in-production"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    allow_self_registration: bool = True
    bootstrap_admin_email: str | None = None
    bootstrap_admin_password: str | None = None
    bootstrap_admin_name: str = "DWIP Administrator"
    rate_limit_per_minute: int = 120
    hf_threat_model: str = "distilbert-base-uncased"
    hf_threat_model_path: str = "bert_cti_darkweb_filter/bert_cti_darkweb_filter"
    threat_model_activation: Literal["auto", "sigmoid", "softmax"] = "auto"
    threat_positive_labels: list[str] = Field(default_factory=list)
    enable_transformer_inference: bool = True
    threat_alert_threshold: float = 70.0
    crawler_user_agent: str = "DWIP-ResearchBot/0.1 (+authorized intelligence collection)"
    crawler_max_bytes: int = 2_000_000
    crawler_allowed_schemes: list[str] = Field(default_factory=lambda: ["http", "https"])

    cors_origins: list[AnyHttpUrl | str] = Field(default_factory=lambda: ["http://localhost:3000"])

    model_config = SettingsConfigDict(
        env_file=(
            "config/.env",
            "config/.env.example",
            "backend/config/.env",
            "backend/config/.env.example",
            ".env",
        ),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @computed_field  # type: ignore[prop-decorator]
    @property
    def sqlalchemy_database_url(self) -> str:
        if self.database_url:
            return self.database_url
        return (
            "postgresql+asyncpg://"
            f"{self.postgres_user}:{self.postgres_password}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_db}"
        )


@lru_cache
def get_settings() -> Settings:
    return Settings()
