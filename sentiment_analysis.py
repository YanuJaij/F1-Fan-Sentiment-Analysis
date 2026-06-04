import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    scores = analyzer.polarity_scores(str(text))
    compound = scores["compound"]
    if compound >= 0.05:
        label = "Positive"
    elif compound <= -0.05:
        label = "Negative"
    else:
        label = "Neutral"
    return pd.Series([compound, label])

for race, filename in [("Canada", "canadian_gp_comments.csv"), ("Miami", "miami_gp_comments.csv")]:
    df = pd.read_csv(filename)
    df[["compound_score", "sentiment"]] = df["text"].apply(get_sentiment)
    output = filename.replace("comments", "sentiment")
    df.to_csv(output, index=False)
    print(f"\n{race} sentiment distribution:")
    print(df["sentiment"].value_counts())
    print(f"Average compound score: {df['compound_score'].mean():.4f}")