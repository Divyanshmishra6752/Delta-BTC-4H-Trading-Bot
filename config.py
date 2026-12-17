import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("DELTA_API_KEY", "")
API_SECRET = os.getenv("DELTA_API_SECRET", "")
BASE_URL = os.getenv("DELTA_BASE_URL", "https://api.delta.exchange")

SYMBOL = os.getenv("SYMBOL", "BTCUSDT")
RESOLUTION = os.getenv("RESOLUTION", "4h")

LIVE_TRADING = os.getenv("LIVE_TRADING", "false").lower() == "true"

STARTING_EQUITY = float(os.getenv("STARTING_EQUITY", 1000))
INITIAL_SIZE = float(os.getenv("INITIAL_SIZE", 0.04))
SIZE_INCREMENT = float(os.getenv("SIZE_INCREMENT", 0.01))
EQUITY_STEP = float(os.getenv("EQUITY_STEP", 500))

RISK_LIMIT_PERCENT = float(os.getenv("RISK_LIMIT_PERCENT", 5))
RR_RATIO = float(os.getenv("RR_RATIO", 2))

MIN_BODY_PERCENT = float(os.getenv("MIN_CANDLE_BODY_PERCENT", 1))
MAX_BODY_PERCENT = float(os.getenv("MAX_CANDLE_BODY_PERCENT", 3))

TELEGRAM_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")