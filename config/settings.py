import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    SMTP_HOST = os.getenv("SMTP_HOST", "smtp.gmail.com")
    SMTP_PORT = int(os.getenv("SMTP_PORT", "587"))
    SMTP_USER = os.getenv("SMTP_USER", "")
    SMTP_PASSWORD = os.getenv("SMTP_PASSWORD", "")
    DATABASE_PATH = os.getenv("DATABASE_PATH", "data/agent.db")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    MAX_MEMORY_MB = int(os.getenv("MAX_MEMORY_MB", "250"))


settings = Settings()
