
import os
import pandas as pd
from binance.client import Client
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
client = Client(API_KEY, API_SECRET)

def create_dataframe(symbol: str, interval="15m", limit=200) -> pd.DataFrame:
    if not symbol.endswith("USDT"):
        symbol = symbol + "USDT"
    klines = client.get_klines(symbol=symbol, interval=interval, limit=limit)
    df = pd.DataFrame(klines, columns=[
        "timestamp","open","high","low","close","volume",
        "close_time","quote_asset_volume","number_of_trades",
        "taker_buy_base_volume","taker_buy_quote_volume","ignore"
    ])
    # tip dönüşümleri
    for col in ["open","high","low","close","volume","quote_asset_volume","taker_buy_base_volume","taker_buy_quote_volume"]:
        df[col] = df[col].astype(float)
    df["timestamp"] = pd.to_datetime(df["timestamp"], unit="ms")
    return df

def get_order_book(symbol: str, limit=100):
    if not symbol.endswith("USDT"):
        symbol = symbol + "USDT"
    try:
        return client.get_order_book(symbol=symbol, limit=limit)
    except Exception as e:
        print(f"{symbol} order book hata: {e}")
        return None

def get_trade_feed(symbol: str, limit=100):
    if not symbol.endswith("USDT"):
        symbol = symbol + "USDT"
    try:
        trades = client.get_recent_trades(symbol=symbol)
        return trades[-limit:] if trades else []
    except Exception as e:
        print(f"{symbol} trade feed hata: {e}")
        return []
