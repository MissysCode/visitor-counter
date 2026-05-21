import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]  # this points to visitor-counter/

class BaseConfig:
    VISITS_DB = os.environ.get("VISITS_DB", str(ROOT / "visits.db"))
    DEBUG = False

#allowed origins for CORS
class DevelopmentConfig(BaseConfig):
    DEBUG = True
    CORS_ALLOWED = os.environ.get("CORS_ALLOWED",
        "http://localhost:1313,http://127.0.0.1:1313")

class ProductionConfig(BaseConfig):
    CORS_ALLOWED = os.environ.get("CORS_ALLOWED",
        "https://missycodes.com")
