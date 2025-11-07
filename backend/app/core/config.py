"""
Application configuration settings
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings"""

    # App Info
    APP_NAME: str = "LaLiga Analytics API"
    API_PREFIX: str = "/api/v1"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "Real-time LaLiga analytics with AI-powered insights"

    # Environment
    ENVIRONMENT: str = "development"
    DEBUG: bool = True

    # API Keys
    FOOTBALL_DATA_API_KEY: str = ""
    HUGGINGFACE_API_KEY: str = ""

    # Database
    DATABASE_URL: str = "sqlite:///./laliga.db"

    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    REDIS_ENABLED: bool = False  # Set to True when Redis is available

    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://localhost:8000",
    ]

    # Cache Settings
    CACHE_TTL: int = 3600  # 1 hour default
    STANDINGS_CACHE_TTL: int = 300  # 5 minutes for live standings
    MATCHES_CACHE_TTL: int = 60  # 1 minute for live matches

    # API Rate Limiting
    FOOTBALL_DATA_RATE_LIMIT: int = 10  # calls per minute

    # LaLiga Competition ID (for football-data.org)
    LALIGA_COMPETITION_ID: int = 2014  # PD = Primera Division
    CURRENT_SEASON: int = 2024

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
