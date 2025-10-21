
import os, requests
from dotenv import load_dotenv
load_dotenv()

def send_telegram_message(message: str):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Telegram env eksik; mesaj gönderilmedi.")
        return
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    try:
        requests.post(url, data={"chat_id": chat_id, "text": message}, timeout=10)
    except Exception as e:
        print(f"Telegram message error: {e}")

def send_telegram_photo(image_path: str, caption: str = "📊 Güncel Coin Sinyal Heatmap"):
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")
    if not token or not chat_id:
        print("Telegram env eksik; foto gönderilmedi.")
        return
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    try:
        with open(image_path, "rb") as photo:
            requests.post(url, data={"chat_id": chat_id, "caption": caption}, files={"photo": photo}, timeout=20)
    except Exception as e:
        print(f"Telegram photo error: {e}")
