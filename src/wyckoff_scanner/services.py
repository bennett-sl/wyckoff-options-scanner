# core logic
import datetime
import pandas as pd
import requests
from .config import Config
from .models import Signal, Spread

# pull recent daily bars from yahoo chart API (plain requests)
# confirmed working via test_sources.py

def get_data(ticker: str, days: int) -> pd.DataFrame:
    end = datetime.datetime.now()
    start = end - datetime.timedelta(days=days + 10)

    period1 = int(start.timestamp())
    period2 = int(end.timestamp())

    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
        f"?period1={period1}&period2={period2}&interval=1d&includePrePost=false"
    )

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
    }
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    data = response.json()

    result = data["chart"]["result"][0]
    timestamps = result["timestamp"]
    quote = result["indicators"]["quote"][0]

    df = pd.DataFrame({
        "Open": quote["open"],
        "High": quote["high"],
        "Low": quote["low"],
        "Close": quote["close"],
        "Volume": quote["volume"],
    }, index=pd.to_datetime(timestamps, unit="s"))

    df = df.dropna()
    if df.empty:
        raise ValueError(f"No data for {ticker}")

    return df.tail(days)


def check_signal(ticker: str, df: pd.DataFrame, cfg: Config) -> Signal:
    """simple volume spike + location check

    high volume and close near the bottom of the recent range → bullish bias
    high volume and close near the top → bearish bias
    """
    recent = df.tail(10)
    avg_vol = recent["Volume"].mean()
    last = df.iloc[-1]
    vol_ratio = float(last["Volume"] / avg_vol) if avg_vol else 0

    high = recent["High"].max()
    low = recent["Low"].min()
    loc = (last["Close"] - low) / (high - low) if high != low else 0.5

    if vol_ratio >= cfg.volume_spike and loc < 0.4:
        return Signal(ticker, "bull", float(last["Close"]), round(vol_ratio, 2),
                      "Volume spike near lows")
    if vol_ratio >= cfg.volume_spike and loc > 0.6:
        return Signal(ticker, "bear", float(last["Close"]), round(vol_ratio, 2),
                      "Volume spike near highs")
    return Signal(ticker, "none", float(last["Close"]), round(vol_ratio, 2),
                  "No clear signal")


def make_spread(signal: Signal, cfg: Config) -> Spread | None:
    """build a $5 wide credit spread idea and check risk

    credit is a rough estimate (about 1% of price), max loss = (width - credit) * 100
    """
    if signal.bias == "none":
        return None

    direction = "bull_put" if signal.bias == "bull" else "bear_call"
    if direction == "bull_put":
        short = round(signal.close * 0.97)
        long = short - cfg.width
    else:
        short = round(signal.close * 1.03)
        long = short + cfg.width

    credit = round(signal.close * 0.01, 2)
    max_loss = round(max(cfg.width - credit, 0) * cfg.multiplier, 2)

    ok = max_loss <= cfg.max_loss
    reason = None if ok else f"Max loss ${max_loss} > limit ${cfg.max_loss}"

    return Spread(direction, float(short), float(long), credit, max_loss, ok, reason)