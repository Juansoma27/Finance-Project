from get_ciks import get_10k_url
from extract_item1a import get_item1a

filings = get_10k_url("0000789019")

for date, url in filings:
    if date.startswith("2022") or date.startswith("2023"):
        text = get_item1a(url)
        print(date, len(text))
        print("START:", text[:300])
        print()
        print("END:", text[-300:])
        print()