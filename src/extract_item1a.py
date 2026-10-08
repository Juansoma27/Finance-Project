import requests
import re
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Juan Soma juan.soma27@gmail.com"}

def get_item1a(url):
    r = requests.get(url, headers = HEADERS)
    r.raise_for_status()

    soup = BeautifulSoup(r.text, "html.parser")
    text = soup.get_text(separator =" ")

    text = text.replace("\xa0", " ") #replace non breaking space with regular space
    candidates = []
    for m in re.finditer(r"Item\s+1A", text,re.IGNORECASE):
        pos = m.start() #char position
        window = text[pos:pos+40]
        if "risk factors" in window.lower():
            candidates.append(pos) #if risk factors is within 40 char from item1a we append

    if not candidates:
        return None

    print("Candidates :", candidates)
    start = candidates[-1]
    print("Using last candidate at", start)

    #same logic fr item 1B
    end_candidates = []
    for m in re.finditer(r"Item\s+1B", text, re.IGNORECASE):
        pos = m.start()
        if pos > start:
            end_candidates.append(pos) #append item1b that comes after 1a

    if not end_candidates:
        return None
        
    end = end_candidates[0]
    return text[start:end] #everyt between 1a

if __name__ == "__main__":
    url = "https://www.sec.gov/Archives/edgar/data/320193/000119312515356351/d17062d10k.htm"
    section = get_item1a(url)
    print(len(section))
    print(section[:500])

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def similarity(text_a, text_b):
    vec = TfidfVectorizer(stop_words = "english") 
    matrix = vec.fit_transform([text_a,text_b])
    return cosine_similarity(matrix[0], matrix[1])[0][0]

if __name__ == "__main__":
    url_2015 = "https://www.sec.gov/Archives/edgar/data/320193/000119312515356351/d17062d10k.htm"
    url_2016 = "https://www.sec.gov/Archives/edgar/data/320193/000162828016020309/a201610-k9242016.htm"

    a = get_item1a(url_2015)
    b = get_item1a(url_2016)
    print(len(a), len(b))
    print(similarity(a,b))
    '''stop_words="english" drops "the", "and", "of"''' 

    #aapl 2015 v 2016 is 0.995 similar, almost nothing changed
    
