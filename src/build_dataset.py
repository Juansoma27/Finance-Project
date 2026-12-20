import time
import os
import csv
from get_ciks import get_10k_url, get_ticker_cik_map
from extract_item1a import get_item1a, similarity, similarity_binary


TICKERS = []
with open("tickers.txt") as f:
    for line in f:
        line = line.strip()
        if line != "":
            TICKERS.append(line.upper())
            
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
    for date, url in filings:
        path = f"data/raw/{ticker}_{date}.txt"

        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                text = f.read()
            print("  ", date, len(text), "(saved)")
        else:
            try:
                text = get_item1a(url)
                if text is None:
                    print("  ", date, "FAILED")
                else:
                    print("  ", date, len(text))
                    with open(path, "w", encoding="utf-8") as f:
                        f.write(text)
            except Exception as e:
                print("  ", date, "ERROR:", e)
                text = None  # mark as failed so we dont reuse last years text
            time.sleep(0.3)

        if text is not None and len(text) < 5000:
            print("  ", date, "TOO SHORT, skipping")
            text = None
        sections.append((date, text))

    lengths = []
    for date, text in sections:
        if text is not None:
            lengths.append(len(text))

    if len(lengths) > 0:
        lengths.sort()
        typical = lengths[len(lengths) // 2]

        cleaned = []
        for date, text in sections:
            if text is not None and len(text) < typical / 2:
                print("  ", date, "much shorter than usual, skipping")
                text = None
            cleaned.append((date, text))
        sections = cleaned
    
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

