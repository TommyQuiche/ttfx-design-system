"""Download daily historical market data via yfinance.

Fetches daily OHLCV history (from 2010-01-01, auto-adjusted) for a set of
benchmark assets and writes one CSV per asset into the data/ directory.

Usage:
    pip install yfinance
    python scripts/download_market_data.py
"""

from pathlib import Path

import yfinance as yf

tickers = {
    "gold": "GC=F",
    "sp500": "^GSPC",
    "nasdaq": "^NDX",
    "oil": "CL=F",
    "bitcoin": "BTC-USD",
}

out_dir = Path(__file__).resolve().parent.parent / "data"
out_dir.mkdir(exist_ok=True)

for name, symbol in tickers.items():
    df = yf.download(symbol, start="2010-01-01", interval="1d", auto_adjust=True)
    df.to_csv(out_dir / f"{name}_daily.csv")
    print(name, len(df), "rows")
