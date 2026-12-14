import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-change-me")
    SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL", "sqlite:///book_recommendations.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    ARTIFACT_DIR = os.getenv("ARTIFACT_DIR", "artifacts")
    REPORT_DIR = os.getenv("REPORT_DIR", "reports")
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    JSON_SORT_KEYS = False
