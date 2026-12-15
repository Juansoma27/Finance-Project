import time
import csv
from get_ciks import get_10k_url, get_ticker_cik_map
from extract_item1a import get_item1a, similarity, similarity_binary


TICKERS = ["AAPL", "NVDA", "MSFT", "JPM", "KO"]
ciks = get_ticker_cik_map()

rows = []

for ticker in TICKERS:
    if ticker not in ciks:
        print(ticker, "not found, skipping")
        continue

    cik = ciks[ticker]
    print("processing", ticker)
    filings = get_10k_url(cik)

    sections = []
    for date,url in filings:
        text = get_item1a(url)
        if text is None:
            print(date, "FAILED")
        else:
            print(date, len(text))
        sections.append((date,text))
        time.sleep(0.3)

    
    for i in range(1, len(sections)):
        prev_date, prev_text = sections[i - 1]
        date, text = sections[i]
        if prev_text is None or text is None:
            continue
        score = similarity(prev_text, text)
        score_binary = similarity_binary(prev_text, text)
        rows.append([ticker, date, score, score_binary])

with open("data/processed/similarity.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ticker", "filing_date", "similarity", "similarity_binary"])
    for row in rows:
        writer.writerow(row)

print("Saved", len(rows), "rows")

