
# Crypto Signal Bot

Gerçek zamanlı Binance verileriyle teknik göstergeler (EMA/RSI/MACD/StochRSI/ATR/VWMA) ve hacim anomalisi tespiti yapar; Telegram’a sinyal gönderir. 
Ayrıca coin bazlı **heatmap** görseli üretip Telegram’a yollar.

## Özellikler
- 🚀/⚠️/❓ Zayıf–Orta–Güçlü **Al/Sat** sinyalleri (çoklu gösterge puanlaması)
- 📊 **Hacim anomalisi** (z-score) bağımsız uyarı
- 🗺️ **Heatmap** görseli (genel durum)
- 📩 Telegram bildirimleri

## Kurulum
```bash
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# .env içini doldurun
```

## Çalıştırma
```bash
python main.py
```

## Coin listesi yönetimi
```bash
python coin_manager.py add BTCUSDT
python coin_manager.py remove OPUSDT
python coin_manager.py list
```

## Uyarı
Bu proje finansal tavsiye değildir. Kullanım sorumluluğu size aittir.
