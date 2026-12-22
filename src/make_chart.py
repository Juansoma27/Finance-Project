import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/processed/results.csv")
df["group"] = pd.qcut(df["similarity"], 5, labels=[1, 2, 3, 4, 5])
means = df.groupby("group", observed=True)["excess_6m"].mean() * 100

labels = ["1", "2", "3", "4", "5"]

colors = []
for value in means:
    if value < 0:
        colors.append("tab:red")
    else:
        colors.append("tab:green")

plt.bar(labels, means, color=colors)
plt.axhline(0, color="black")
plt.xlabel("Group (1 = changed most, 5 = changed least)")
plt.ylabel("Average 6-month excess return (%)")
plt.title("Returns after 10-K filings, by how much Risk Factors changed")
plt.tight_layout()
plt.savefig("images/quintile_returns.png")
print("Saved chart")

