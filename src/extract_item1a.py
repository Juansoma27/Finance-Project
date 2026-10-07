import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Juan Soma juan.soma27@gmail.com"}

url = "https://www.sec.gov/Archives/edgar/data/320193/000119312515356351/d17062d10k.htm"

r = requests.get(url, headers = HEADERS)
r.raise_for_status()

soup = BeautifulSoup(r.text, "html.parser")
text = soup.get_text(separator =" ")

'''print(len(text))
print(text[:2000])'''

import re

matches = []
for m in re.finditer(r"Item\s+1A", text, re.IGNORECASE): #item then 1+ whitespace char then 1A
    matches.append(m.start())

print("Found", len(matches), "matches at:", matches)

for pos in matches:
    print(pos)
    print(repr(text[pos:pos+100]))
    print()

text = text.replace("\xa0", " ") #replace non breaking space with regular space
candidates = []
for m in re.finditer(r"Item\s+1A", text,re.IGNORECASE):
    pos = m.start() #char position
    window = text[pos:pos+40]
    if "risk factors" in window.lower():
        candidates.append(pos) #if risk factors is within 40 char from item1a we append

print("Candidates :", candidates)
start = candidates[-1]
print("Using last candidate at", start)

#same logic fr item 1B
end_candidates = []
for m in re.finditer(r"Item\s+1B", text, re.IGNORECASE):
    pos = m.start()
    if pos > start:
        end_candidates.append(pos) #append item1b that comes after 1a

end = end_candidates[0]
item1a = text[start:end] #everyt between 1a
print("length :", len(item1a))
print(item1a[:500])



