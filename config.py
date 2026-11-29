from pydantic import model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

LOCAL_DATABASE_URL = "postgresql+psycopg://appuser:appsecret@localhost:5432/appdb"


class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str | None = None
    sql_echo: bool = False
    cors_allowed_origins: str = ""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    @model_validator(mode="after")
    def require_database_url_in_production(self) -> "Settings":
        if self.app_env.lower() == "production" and not self.database_url:
            raise ValueError("DATABASE_URL must be set when APP_ENV=production")
        return self

    @property
    def resolved_database_url(self) -> str:
        return self.database_url or LOCAL_DATABASE_URL

    @property
    def cors_origins(self) -> list[str]:
        return [
            origin.strip()
            for origin in self.cors_allowed_origins.split(",")
            if origin.strip()
        ]


settings = Settings()
