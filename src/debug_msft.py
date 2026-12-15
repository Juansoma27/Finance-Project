import re
import requests
from bs4 import BeautifulSoup
from get_ciks import HEADERS, get_10k_url

filings = get_10k_url("0000789019")  # microsoft

for date, url in filings:
    if "2023" in date:
        r = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(r.text, "html.parser")
        text = soup.get_text(separator=" ")
        text = text.replace("\xa0", " ")
        text = re.sub(r"\s+", " ", text)

        for m in re.finditer(r"risk factors", text, re.IGNORECASE):
            pos = m.start()
            print(pos, text[pos-60:pos+60])
            print()

        pos = text.find("Our operations and financial results are subject to various risks ")
        print("Sentence at", pos)
        print(text[pos-150:pos+50])
