import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]

# Carrega o .env pelo caminho absoluto, independente de onde o script é executado
load_dotenv(BASE_DIR / ".env")

API_KEY = os.getenv("API_KEY")

DATABASE = os.getenv("DATABASE")

USER = os.getenv("USER")

PASSWORD = os.getenv("PASSWORD")

PORT = os.getenv("PORT")

DB_HOST = os.getenv("WEATHER_DB_HOST")

BASE_URL = os.getenv("BASE_URL", "https://api.openweathermap.org/data/2.5")

OUTPUT_RAW_PATH = BASE_DIR / "data" / "raw" / "weather_data.json"

OUTPUT_PROCESSED_PATH = BASE_DIR / "data" / "processed" / "weather_data.parquet"

REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))

if not API_KEY:
    raise RuntimeError("API_KEY não encontrada. Verifique o arquivo .env.")
