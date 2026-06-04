import pandas as pd

canada_df = pd.read_csv("canadian_gp_sentiment.csv")
miami_df = pd.read_csv("miami_gp_sentiment.csv")

canada_df["race"] = "Canada"
miami_df["race"] = "Miami"

df = pd.concat([canada_df, miami_df], ignore_index=True)

#List of all the drivers names/nicknames
drivers = {
    "Verstappen": ["verstappen", "max verstappen", "super max"],
    "Norris":     ["norris", "lando", "ln4"],
    "Leclerc":    ["leclerc", "charles", "sharl"],
    "Hamilton":   ["hamilton", "lewis", "ham"],
    "Russell":    ["russell", "george", "russel"],
    "Piastri":    ["piastri", "oscar"],
    "Sainz":      ["sainz", "carlos", "operator"],
    "Alonso":     ["alonso", "fernando", "nando", "sigma", "chad"],
    "Perez":      ["perez", "checo", "sergio"],
    "Stroll":     ["stroll", "lance"],
    "Antonelli":  ["antonelli", "kimi", "ant"],
    "Hulkenberg": ["hulkenberg", "hulk"],
    "Lawson":     ["lawson", "liam"],
    "Albon":      ["albon", "alex"],
    "Colapinto":  ["colapinto", "franco"],
    "Bearman":    ["bearman", "ollie"],
    "Hadjar":     ["hadjar", "isack"],
    "Lindblad":   ["lindblad", "arvid"],
    "Bortoleto":  ["bortoleto", "gabriel"],
    "Ocon":       ["ocon", "esteban"],
    "Bottas":     ["bottas", "valtteri"],
    "Gasly":      ["gasly", "pierre"]
}

def find_drivers(text):
    text = str(text).lower()
    mentioned = []
    for driver, keywords in drivers.items():
        if any(kw in text for kw in keywords):
            mentioned.append(driver)
    return mentioned if mentioned else None

df["drivers_mentioned"] = df["text"].apply(find_drivers)

exploded = df.dropna(subset=["drivers_mentioned"]).explode("drivers_mentioned")

summary = exploded.groupby(["race", "drivers_mentioned"]).agg(
    mention_count=("compound_score", "count"),
    avg_sentiment=("compound_score", "mean"),
    positive=("sentiment", lambda x: (x == "Positive").sum()),
    neutral=("sentiment", lambda x: (x == "Neutral").sum()),
    negative=("sentiment", lambda x: (x == "Negative").sum()),
).reset_index()

summary = summary.sort_values(["race", "mention_count"], ascending=[True, False])
summary.to_csv("driver_sentiment.csv", index=False)

print(summary.to_string(index=False))