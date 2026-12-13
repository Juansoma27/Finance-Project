import re
import requests
from bs4 import BeautifulSoup
from get_ciks import HEADERS

url = "https://www.sec.gov/Archives/edgar/data/1045810/000104581024000029/nvda-20240128.htm"

r = requests.get(url, headers=HEADERS)
r.raise_for_status()
soup = BeautifulSoup(r.text, "html.parser")
text = soup.get_text(separator=" ")
text = text.replace("\xa0", " ")

print("Length:", len(text))

for m in re.finditer(r"Item\s+1A", text, re.IGNORECASE):
    pos = m.start()
    print("1A at", pos, repr(text[pos:pos+100]))

for m in re.finditer(r"Item\s+1B", text, re.IGNORECASE):
    pos = m.start()
    print("1B at", pos, repr(text[pos:pos+100]))