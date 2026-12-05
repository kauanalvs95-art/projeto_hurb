from pydantic_settings import BaseSettings, SettingsConfigDict 
from os import getenv
import os

class Settings (BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        extra="ignore"
        )
    database_url: str = getenv("DATABASE_URL")    

settings = Settings()