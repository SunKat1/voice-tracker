from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    app_name: str
    debug: bool = False
    database_url: str
    ai_api_key: str
    cors_origins: list[str] = ["http://localhost:3000"]

settings = Settings()