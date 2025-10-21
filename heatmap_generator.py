
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_signal_heatmap(signal_dict, filename="coin_signal_heatmap.png"):
    df = pd.DataFrame.from_dict(signal_dict, orient='index', columns=['Sinyal'])
    mapping = {
        "GÜÇLÜ AL": 2, "ORTA AL": 1, "ZAYIF AL": 0.5, "NÖTR": 0,
        "ZAYIF SAT": -0.5, "ORTA SAT": -1, "GÜÇLÜ SAT": -2,
        "ANOMALİK HACİM": 3
    }
    df['SinyalSkor'] = df['Sinyal'].map(mapping)
    plt.figure(figsize=(12, max(2, len(df) * 0.5)))
    sns.heatmap(df[['SinyalSkor']].T, cmap="RdYlGn",
                annot=df['Sinyal'].T.values.reshape(1, -1),
                fmt="", cbar=False, linewidths=0.5, linecolor='gray')
    plt.yticks([])
    plt.xticks(rotation=45, ha='right')
    plt.title("📊 Coin Sinyal Heatmap")
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()
