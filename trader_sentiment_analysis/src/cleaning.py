import pandas as pd

def preprocess(trades_df, sentiment_df):
    trades_df["Date"] = pd.to_datetime(trades_df["time"]).dt.date
    sentiment_df["Date"] = pd.to_datetime(sentiment_df["Date"]).dt.date
    merged_df = pd.merge(trades_df, sentiment_df, on="Date", how="left")
    merged_df["Classification"] = merged_df["Classification"].fillna("Unknown")
    return merged_df
