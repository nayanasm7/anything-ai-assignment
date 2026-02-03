import matplotlib.pyplot as plt
import seaborn as sns

def plot_sentiment_distribution(merged_df):
    sns.countplot(data=merged_df, x="Classification")
    plt.xticks(rotation=45)
    plt.show()
