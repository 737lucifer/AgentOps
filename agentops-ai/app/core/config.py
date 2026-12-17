from functools import lru_cache
from typing import Literal

from pydantic import Field, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Application configuration
    app_name: str = "AgentOps AI"
    app_version: str = "0.1.0"

    app_env: Literal["dev", "test", "prod"] = "dev"

    debug: bool = False

    log_level: Literal[
        "DEBUG", "INFO", "WARNING", "ERROR"
    ] = "INFO"

    # Agent configuration-*
    max_agent_steps: int = Field(
        default=10,
        ge=1,
        le=50
    )

    llm_timeout_seconds: int = Field(
        default=30,
        ge=1,
        le=120
    )

    max_tokens_per_incident: int = Field(
        default=8000,
        ge=1000,
        le=100000
    )

    # LLM configuration
    llm_provider: Literal[
        "groq", "openai", "gemini", "ollama"
    ] = "groq"

    llm_api_key: SecretStr | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        env_ignore_empty=True,
        frozen=True,
        hide_input_in_errors=True
    )

    @model_validator(mode="after")
    def validate_production_config(self):
        if self.app_env == "prod" and self.debug:
            raise ValueError(
                "Debug mode must be disabled in production"
            )

        return self


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()