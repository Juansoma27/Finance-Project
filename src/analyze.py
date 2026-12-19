import pandas as pd

df = pd.read_csv("data/processed/results.csv")

for col in ["similarity", "similarity_binary"]:
    df["group"] = pd.qcut(df[col], 5, labels=[1, 2, 3, 4, 5])
    summary = df.groupby("group", observed=True)["excess_6m"].agg(["count", "mean", "std"])

    print("Groups by", col, "(1 = changed most, 5 = changed least)")
    print(summary)

    low = summary.loc[1, "mean"]
    high = summary.loc[5, "mean"]
    print("Group 5 minus group 1:", high - low)