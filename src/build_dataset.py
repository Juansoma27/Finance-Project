import time
import csv
from get_ciks import get_10k_url
from extract_item1a import get_item1a, similarity

TICKER = "NVDA"
CIK = "0001045810"

filings = get_10k_url(CIK)

sections = []
for date,url in filings:
    text = get_item1a(url)
    if text is None:
        print(date, "FAILED")
    else:
        print(date, len(text))
    sections.append((date,text))
    time.sleep(0.3)

rows = []
for i in range(1, len(sections)):
    prev_date, prev_text = sections[i - 1]
    date, text = sections[i]
    if prev_text is None or text is None:
        continue
    score = similarity(prev_text, text)
    rows.append([TICKER, date, score])

with open("data/processed/similarity.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ticker", "filing_date", "similarity"])
    for row in rows:
        writer.writerow(row)

print("Saved", len(rows), "rows")

