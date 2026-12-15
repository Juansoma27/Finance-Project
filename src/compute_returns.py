import csv
import pandas as pd

prices = pd.read_csv("data/raw/prices.csv", index_col="Date", parse_dates=True)


def six_month_return(ticker, date):
    series = prices[ticker].dropna()
    after = series[series.index > date]
    if len(after) < 127:
        return None
    start_price = after.iloc[0]
    end_price = after.iloc[126]
    return end_price / start_price - 1


rows = []
skipped = 0

with open("data/processed/similarity.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        ticker = row["ticker"]
        date = row["filing_date"]

        stock = six_month_return(ticker, date)
        market = six_month_return("SPY", date)

        if stock is None or market is None:
            skipped = skipped + 1
            continue

        excess = stock - market
        rows.append([ticker, date, row["similarity"], row["similarity_binary"], stock, market, excess])

with open("data/processed/results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ticker", "filing_date", "similarity", "similarity_binary", "stock_6m", "market_6m", "excess_6m"])
    for row in rows:
        writer.writerow(row)

print("Saved", len(rows), "rows")
print("Skipped", skipped, "rows (not enough price data yet)")