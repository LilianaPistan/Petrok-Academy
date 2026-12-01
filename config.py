# config.py
import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "change-me-in-production")
    DATABASE_PATH = os.getenv("DATABASE_PATH", str(BASE_DIR / "petrok_academy.db"))
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"
    SESSION_COOKIE_SECURE = os.getenv("SESSION_COOKIE_SECURE", "False").lower() in {"1", "true", "yes"}
    WTF_CSRF_ENABLED = False
    JSON_SORT_KEYS = False
    DEBUG = os.getenv("FLASK_DEBUG", "False").lower() in {"1", "true", "yes"}
