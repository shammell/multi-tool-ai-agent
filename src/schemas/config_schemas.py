from pydantic import BaseModel, Field
from typing import Optional


class SmtpConfig(BaseModel):
    host: str = Field(default="smtp.gmail.com")
    port: int = Field(default=587)
    username: str
    password: str
    use_tls: bool = Field(default=True)


class Config(BaseModel):
    smtp: SmtpConfig
    db_path: str = Field(default="data/agent.db")
    log_level: str = Field(default="INFO")
    max_memory_mb: int = Field(default=60)
    max_search_results: int = Field(default=10)
