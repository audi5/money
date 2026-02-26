"""Load configuration from environment."""

import os
from pathlib import Path

from dotenv import load_dotenv

# Load .env from project root (parent of src)
_env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(_env_path)


def get(key: str, default: str = "") -> str:
    return os.environ.get(key, default).strip()


# Alpaca
ALPACA_API_KEY = get("ALPACA_API_KEY")
ALPACA_SECRET_KEY = get("ALPACA_SECRET_KEY")
ALPACA_BASE_URL = get("ALPACA_BASE_URL", "https://paper-api.alpaca.markets")  # paper by default

# Optional: paper vs live
ALPACA_PAPER = get("ALPACA_PAPER", "true").lower() in ("1", "true", "yes")
