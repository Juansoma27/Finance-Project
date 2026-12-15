import csv
import yfinance as yf

tickers = []
with open ("data/processed/similarity.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row["ticker"] not in tickers:
            tickers.append(row["ticker"])

tickers.append("SPY")

print("Downloading", len(tickers), "tickers")

data = yf.download(tickers, start="2014-01-01", auto_adjust=True) #auto adjust = adjust prices for stock splits (rewrites old prices)
prices = data["Close"]
prices.to_csv("data/raw/prices.csv")

print(prices.shape)
print(prices.tail())
