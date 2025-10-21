
import ta.trend
import ta.momentum
import ta.volatility
import ta.volume

def detect_volume_anomaly_zscore(df, window=20, z_threshold=3.0):
    try:
        if df is None or len(df) < window + 1:
            return False
        volumes = df['volume'].iloc[-(window+1):-1]
        mean_vol = volumes.mean()
        std_vol = volumes.std()
        current_vol = df['volume'].iloc[-1]
        if std_vol == 0:
            return False
        z_score = (current_vol - mean_vol) / std_vol
        return z_score > z_threshold
    except Exception as e:
        print(f"Hacim anomali z-score tespiti hatası: {e}")
        return False

def generate_signal(df, order_book, trade_feed, symbol):
    try:
        # Bağımsız hacim anomalisi uyarısı
        if detect_volume_anomaly_zscore(df):
            return f"📊 {symbol}: **HACİM ANOMALİSİ** 🚨\nHacim son 20 periyotta ortalamanın üstünde."

        df['ema20'] = ta.trend.EMAIndicator(close=df['close'], window=20).ema_indicator()
        df['rsi'] = ta.momentum.RSIIndicator(close=df['close'], window=14).rsi()
        macd = ta.trend.MACD(close=df['close'])
        df['macd'] = macd.macd()
        df['macd_signal'] = macd.macd_signal()
        stoch_rsi = ta.momentum.StochRSIIndicator(close=df['close'], window=14, smooth1=3, smooth2=3)
        df['stoch_k'] = stoch_rsi.stochrsi_k()
        df['stoch_d'] = stoch_rsi.stochrsi_d()
        df['atr'] = ta.volatility.AverageTrueRange(high=df['high'], low=df['low'], close=df['close'], window=14).average_true_range()
        df['vwma'] = ta.volume.VolumeWeightedAveragePrice(high=df['high'], low=df['low'], close=df['close'], volume=df['volume'], window=20).volume_weighted_average_price()

        price = df['close'].iloc[-1]
        ema20 = df['ema20'].iloc[-1]
        rsi = df['rsi'].iloc[-1]
        macd_val = df['macd'].iloc[-1]
        macd_signal = df['macd_signal'].iloc[-1]
        stoch_k = df['stoch_k'].iloc[-1]
        stoch_d = df['stoch_d'].iloc[-1]
        atr = df['atr'].iloc[-1]
        vwma = df['vwma'].iloc[-1]
        atr_threshold = df['atr'].rolling(window=14).mean().iloc[-1]

        # Puanlama (AL)
        buy_score = 0
        buy_score += 1 if rsi < 30 else 0
        buy_score += 1 if macd_val > macd_signal else 0
        buy_score += 1 if price > ema20 else 0
        buy_score += 1 if (stoch_k < 20 and stoch_k > stoch_d) else 0
        buy_score += 1 if price > vwma else 0
        buy_score += 1 if atr > atr_threshold else 0

        # Puanlama (SAT)
        sell_score = 0
        sell_score += 1 if rsi > 70 else 0
        sell_score += 1 if macd_val < macd_signal else 0
        sell_score += 1 if price < ema20 else 0
        sell_score += 1 if (stoch_k > 80 and stoch_k < stoch_d) else 0
        sell_score += 1 if price < vwma else 0
        sell_score += 1 if atr > atr_threshold else 0

        if buy_score >= 5:
            return (f"🚀 {symbol}: **GÜÇLÜ AL**\n"
                    f"RSI={rsi:.2f}, MACD: {macd_val:.2f}>{macd_signal:.2f}\n"
                    f"Fiyat>EMA20 {price:.2f}>{ema20:.2f}, StochK>D: {stoch_k:.2f}>{stoch_d:.2f}\n"
                    f"VWMA={vwma:.2f}, ATR={atr:.4f}")
        elif buy_score >= 3:
            return (f"⚠️ {symbol}: **ORTA AL** (puan {buy_score}/6)\n"
                    f"RSI={rsi:.2f}, MACD: {macd_val:.2f}>{macd_signal:.2f}, EMA20 {ema20:.2f}")
        elif buy_score >= 1:
            return (f"❓ {symbol}: **ZAYIF AL** (puan {buy_score}/6)\n"
                    f"RSI={rsi:.2f}, MACD {macd_val:.2f}/{macd_signal:.2f}")

        if sell_score >= 5:
            return (f"🔻 {symbol}: **GÜÇLÜ SAT**\n"
                    f"RSI={rsi:.2f}, MACD: {macd_val:.2f}<{macd_signal:.2f}\n"
                    f"Fiyat<EMA20 {price:.2f}<{ema20:.2f}, StochK<D: {stoch_k:.2f}<{stoch_d:.2f}\n"
                    f"VWMA={vwma:.2f}, ATR={atr:.4f}")
        elif sell_score >= 3:
            return (f"⚠️ {symbol}: **ORTA SAT** (puan {sell_score}/6)\n"
                    f"RSI={rsi:.2f}, MACD: {macd_val:.2f}<{macd_signal:.2f}, EMA20 {ema20:.2f}")
        elif sell_score >= 1:
            return (f"❓ {symbol}: **ZAYIF SAT** (puan {sell_score}/6)\n"
                    f"RSI={rsi:.2f}, MACD {macd_val:.2f}/{macd_signal:.2f}")

        return None
    except Exception as e:
        print(f"{symbol} için sinyal üretilemedi: {e}")
        return None
