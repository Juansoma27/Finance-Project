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

def past_return(ticker, date):
    series = prices[ticker].dropna()
    before = series[series.index <= date]
    if len(before) < 127:
        return None
    end_price = before.iloc[-1]
    start_price = before.iloc[-127]
    return end_price/ start_price - 1


rows = []
skipped = 0

with open("data/processed/similarity.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        ticker = row["ticker"]
        date = row["filing_date"]

        stock = six_month_return(ticker, date)
        market = six_month_return("SPY", date)
        past_stock = past_return(ticker,date)
        past_market = past_return("SPY", date)

        if stock is None or market is None or past_stock is None or past_market is None:
            skipped = skipped + 1
            continue

        excess = stock - market
        momentum = past_stock - past_market
        rows.append([ticker, date, row["similarity"], row["similarity_binary"], stock, market, excess, momentum])

with open("data/processed/results.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ticker", "filing_date", "similarity", "similarity_binary", "stock_6m", "market_6m", "excess_6m", "momentum_6m"])
    for row in rows:
        writer.writerow(row)

print("Saved", len(rows), "rows")
print("Skipped", skipped, "rows (not enough price data)")