
import time, os
from dotenv import load_dotenv
from coin_manager import load_coin_list
from data_fetcher import create_dataframe, get_order_book, get_trade_feed
from signal_generator import generate_signal
from heatmap_generator import generate_signal_heatmap
from telegram_bot import send_telegram_message, send_telegram_photo

load_dotenv()
coin_list = load_coin_list()

def classify_level(signal_text: str) -> str:
    if not signal_text:
        return "NÖTR"
    s = signal_text.upper()
    if "GÜÇLÜ AL" in s: return "GÜÇLÜ AL"
    if "ORTA AL" in s:  return "ORTA AL"
    if "ZAYIF AL" in s: return "ZAYIF AL"
    if "GÜÇLÜ SAT" in s: return "GÜÇLÜ SAT"
    if "ORTA SAT" in s:  return "ORTA SAT"
    if "ZAYIF SAT" in s: return "ZAYIF SAT"
    if "HACİM ANOMALİSİ" in s: return "ANOMALİK HACİM"
    return "NÖTR"

while True:
    signal_dict = {}
    for coin in coin_list:
        try:
            df = create_dataframe(coin)
            ob = get_order_book(coin)
            trades = get_trade_feed(coin)
            signal = generate_signal(df, ob, trades, coin)
            level = classify_level(signal)
            signal_dict[coin] = level
            # Güçlü ya da hacim anomalisi ise anında mesaj
            if signal and ("GÜÇLÜ" in signal or "ANOMALİ" in signal):
                send_telegram_message(signal)
            print(f"{coin} -> {level}")
        except Exception as e:
            print(f"{coin} hata: {e}")
            send_telegram_message(f"⚠️ {coin} hata: {e}")
        time.sleep(1)  # API rate limit

    # Heatmap üret ve gönder
    generate_signal_heatmap(signal_dict)
    if os.path.exists("coin_signal_heatmap.png"):
        send_telegram_photo("coin_signal_heatmap.png", caption="📊 Güncel Coin Sinyal Heatmap")

    time.sleep(60)
