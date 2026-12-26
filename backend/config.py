import os

APP_NAME = "NEXTRA AI"
APP_VERSION = "1.0.0"

MARKET = "NSE"
TRADING_MODE = "PAPER"

INITIAL_CAPITAL = 10_000.00
MAX_RISK_PER_POSITION = 0.02
MAX_OPEN_POSITIONS = 10

MAX_RISK_AMOUNT = (
    INITIAL_CAPITAL * MAX_RISK_PER_POSITION
)

def get_public_config():
    return {
        "app_name": APP_NAME,
        "version": APP_VERSION,
        "market": MARKET,
        "trading_mode": TRADING_MODE,
        "initial_capital": INITIAL_CAPITAL,
        "max_risk_percent": 2,
        "max_risk_amount": MAX_RISK_AMOUNT,
        "max_open_positions": MAX_OPEN_POSITIONS
    }
