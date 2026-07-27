import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Config:
    BASE_DIR = Path(__file__).resolve().parent.parent

    SETTINGS_FILE = BASE_DIR / "config" / "settings.yaml"

    with open(SETTINGS_FILE, "r", encoding="utf-8") as file:
        settings = yaml.safe_load(file)

    EMAIL = os.getenv("EMAIL_ADDRESS")
    EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")