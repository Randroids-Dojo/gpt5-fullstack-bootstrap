from __future__ import annotations

from pydantic import BaseModel, Field
import os
from typing import List


class Settings(BaseModel):
    database_url: str = Field(default_factory=lambda: os.getenv("DATABASE_URL", ""))
    redis_url: str = Field(default_factory=lambda: os.getenv("REDIS_URL", "redis://localhost:6379/0"))
    auth_issuer: str = Field(default_factory=lambda: os.getenv("AUTH_ISSUER", ""))
    auth_audience: str = Field(default_factory=lambda: os.getenv("AUTH_AUDIENCE", ""))
    cors_origins: List[str] = Field(default_factory=lambda: os.getenv("CORS_ORIGINS", "http://localhost:5173").split(","))
    log_level: str = Field(default_factory=lambda: os.getenv("LOG_LEVEL", "info"))


settings = Settings()
