
import math
import yfinance as yf

ALLOWED_INTERVALS = {"1m", "5m", "15m", "30m", "1h", "1d"}
ALLOWED_PERIODS = {"1d", "5d", "1mo", "3mo", "6mo", "1y"}


def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()

    if not symbol or len(symbol) > 30:
        raise ValueError("Invalid stock symbol")

    if not symbol.replace(".", "").replace("-", "").isalnum():
        raise ValueError("Invalid stock symbol")

    return symbol if symbol.endswith(".NS") else f"{symbol}.NS"


def fetch_market_data(
    symbol: str,
    interval: str = "5m",
    period: str = "5d"
):
    if interval not in ALLOWED_INTERVALS:
        raise ValueError("Unsupported interval")

    if period not in ALLOWED_PERIODS:
        raise ValueError("Unsupported period")

    ticker = validate_symbol(symbol)

    try:
        df = yf.Ticker(ticker).history(
            period=period,
            interval=interval,
            auto_adjust=False
        )

        if df.empty:
            return {
                "status": "unavailable",
                "symbol": ticker,
                "source": "Yahoo Finance",
                "message": "No market data was returned.",
                "candles": []
            }

        df = df.dropna(
            subset=["Open", "High", "Low", "Close", "Volume"]
        )

        candles = []
        rejected_rows = 0

        for timestamp, row in df.iterrows():
            try:
                opening = float(row["Open"])
                high = float(row["High"])
                low = float(row["Low"])
                close = float(row["Close"])
                volume = float(row["Volume"])

                values = [opening, high, low, close, volume]

                if not all(math.isfinite(v) for v in values):
                    rejected_rows += 1
                    continue

                if min(opening, high, low, close) <= 0 or volume < 0:
                    rejected_rows += 1
                    continue

                if high < max(opening, close, low):
                    rejected_rows += 1
                    continue

                if low > min(opening, close, high):
                    rejected_rows += 1
                    continue

                candles.append({
                    "timestamp": timestamp.isoformat(),
                    "open": opening,
                    "high": high,
                    "low": low,
                    "close": close,
                    "volume": int(volume)
                })

            except (TypeError, ValueError, OverflowError):
                rejected_rows += 1

        if not candles:
            return {
                "status": "unavailable",
                "symbol": ticker,
                "source": "Yahoo Finance",
                "message": "No valid candles passed data checks.",
                "candles": []
            }

        return {
            "status": "available",
            "symbol": ticker,
            "source": "Yahoo Finance",
            "data_type": "Historical or delayed; not guaranteed live",
            "interval": interval,
            "period": period,
            "candle_count": len(candles),
            "rejected_rows": rejected_rows,
            "quality": (
                "passed" if rejected_rows == 0
                else "passed_with_rejections"
            ),
            "candles": candles
        }

    except Exception as error:
        return {
            "status": "error",
            "symbol": ticker,
            "source": "Yahoo Finance",
            "message": str(error),
            "candles": []
        }
