import re
import requests
from bs4 import BeautifulSoup
from get_ciks import HEADERS, get_ticker_cik_map, get_10k_url

ticker = input("Ticker: ").upper()
year = input("Year: ")

ciks = get_ticker_cik_map()
filings = get_10k_url(ciks[ticker])

for date, url in filings:
    if year in date:
        print(url)
        r = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(r.text, "html.parser")
        text = soup.get_text(separator=" ")
        text = text.replace("\xa0", " ")
        text = re.sub(r"\s+", " ", text)

        for m in re.finditer(r"Item\s+1A", text, re.IGNORECASE):
            pos = m.start()
            print(pos, text[pos:pos+120])
            print()