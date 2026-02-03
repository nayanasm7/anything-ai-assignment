from scipy.stats import pearsonr

def sentiment_behavior_summary(merged_df):
    return merged_df.groupby("Classification").agg(
        pnl_sum=("closedPnL","sum"),
        leverage_mean=("leverage","mean"),
        trade_count=("closedPnL","count")
    ).reset_index()

def correlation_test(merged_df):
    clean = merged_df.dropna(subset=["FearGreed","leverage"])
    corr, pval = pearsonr(clean["FearGreed"], clean["leverage"])
    return corr, pval
