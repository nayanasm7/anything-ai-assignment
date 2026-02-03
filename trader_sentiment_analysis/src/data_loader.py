import pandas as pd

def load_data(trades_path, sentiment_path):
    trades_df = pd.read_csv(trades_path)
    sentiment_df = pd.read_csv(sentiment_path)
    return trades_df, sentiment_df
