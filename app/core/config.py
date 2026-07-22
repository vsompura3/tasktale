from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = None
    version: str = None
    secret_key: str = None
    access_token_expiry_minutes: int = None
    refresh_token_expiry_days: int = None
    algorithm: str = 'HS256'
    database_url: str = None
    api_version: str = '/api/v1'
    echo: bool = True
    aws_access_key: str = None
    aws_secret_key: str = None
    aws_region: str = None

    model_config = SettingsConfigDict(env_file=".env")



settings = Settings()