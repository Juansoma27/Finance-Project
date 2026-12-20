from get_ciks import get_10k_url
from extract_item1a import get_item1a

filings = get_10k_url("0000059478")  # eli lilly

for date, url in filings:
    if "2024" in date or "2025" in date:
        text = get_item1a(url)
        print(date, len(text))
        print("START:", text[:300])
        print()
        print("END:", text[-300:])
        print()