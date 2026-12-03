from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    api_title: str = "FORZY Digital Twin API"
    api_description: str = "API de inferência híbrida (Clássico/QML) para predição de falhas industriais."
    api_version: str = "1.0.0"
    max_history_records: int = 100

    class Config:
        env_file = ".env"

settings = Settings()
