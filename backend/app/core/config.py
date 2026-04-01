from pathlib import Path


class Settings:
    APP_NAME = "WordMaid"
    API_PREFIX = "/api"
    BASE_DIR = Path(__file__).resolve().parents[3]
    DATA_DIR = BASE_DIR / "data"
    UPLOAD_DIR = DATA_DIR / "uploads"
    OUTPUT_DIR = DATA_DIR / "outputs"
    BACKUP_DIR = DATA_DIR / "backups"
    LOG_DIR = DATA_DIR / "logs"
    TEMPLATE_DIR = BASE_DIR / "templates"
    DB_PATH = DATA_DIR / "wordmaid.db"
    ALLOWED_EXTENSIONS = {".docx", ".doc"}


settings = Settings()
