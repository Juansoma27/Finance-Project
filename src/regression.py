import pandas as pd
import statsmodels.formula.api as smf

df = pd.read_csv("data/processed/results.csv")
df["year"] = df["filing_date"].str[:4]

print(df[df["similarity"] <= 0.8][["ticker", "filing_date", "similarity", "excess_6m"]])

model = smf.ols("excess_6m ~ similarity + momentum_6m + C(year)", data=df)
result = model.fit(cov_type="cluster", cov_kwds={"groups": df["ticker"]})

#result params hold every coef
print("similarity coefficient:", result.params["similarity"])
print("similarity p-value:", result.pvalues["similarity"])
print("momentum coefficient:", result.params["momentum_6m"])
print("momentum p-value:", result.pvalues["momentum_6m"])

df2 = df[df["similarity"] > 0.8]
print("Without rows with similarity below 0.8:", len(df), "->", len(df2), "rows")

model2 = smf.ols("excess_6m ~ similarity + momentum_6m + C(year)", data=df2)
result2 = model2.fit(cov_type="cluster", cov_kwds={"groups": df2["ticker"]})

print("similarity coefficient:", result2.params["similarity"])
print("similarity p-value:", result2.pvalues["similarity"])