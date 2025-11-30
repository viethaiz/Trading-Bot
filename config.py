import os
from dotenv import load_dotenv

# Load file .env
load_dotenv()


class Config:
    """Class chứa toàn bộ cấu hình từ .env."""

    # ---------------------------
    # Binance API
    # ---------------------------
    KEY = os.getenv("BINANCE_KEY")
    SECRET = os.getenv("BINANCE_SECRET")
    BASE_URL = os.getenv("BASE_URL")

    # ---------------------------
    # Entry Settings
    # ---------------------------
    ALLOWED_RANGE_PCT = float(os.getenv("ALLOWED_RANGE_PCT", 0.0005))
    TICK_SIZE = float(os.getenv("TICK_SIZE", 0.1))
    TICKS_OPT = int(os.getenv("TICKS_OPT", 40))

    # ---------------------------
    # Modify Settings
    # ---------------------------
    MODIFY_MIN_GAP_MS = int(os.getenv("MODIFY_MIN_GAP_MS", 300))
    MODIFY_MAX_PER_MIN = int(os.getenv("MODIFY_MAX_PER_MIN", 30))
    MODIFY_TICK_THRESHOLD = int(
        os.getenv("MODIFY_TICK_THRESHOLD", 100)
    )

    # ---------------------------
    # Stop Loss Settings
    # ---------------------------
    SL_RANGE_PCT = float(os.getenv("SL_RANGE_PCT", 0.005))

    # ---------------------------
    # Logging
    # ---------------------------
    LOG_FOLDER = os.getenv("LOG_FOLDER", "logs")
