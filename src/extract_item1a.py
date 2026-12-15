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
    text = re.sub(r"\s+", " ", text)
    starts = []
    for m in re.finditer(r"Item\s+1A", text,re.IGNORECASE):
        pos = m.start() #char position
        window = text[pos:pos+40]
        if "riskfactors" in window.replace(" ", "").lower():
            starts.append(pos) #if risk factors is within 40 char from item1a we append

    ends = []
    #same logic fr item 1B
    for m in re.finditer(r"Item\s+1B", text, re.IGNORECASE):
        ends.append(m.start())

    best = None
    for end in ends:
        start = None
        for s in starts:
            if s < end:
                start = s
        if start is None:
            continue
        if best is None or (end - start) > (best[1] - best[0] ):
            best = (start, end)

    if best is None:
        return None
    return text[best[0]:best[1]]

    


from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def similarity(text_a, text_b):
    vec = TfidfVectorizer(stop_words = "english") 
    matrix = vec.fit_transform([text_a,text_b])
    return cosine_similarity(matrix[0], matrix[1])[0][0]

def similarity_binary(text_a, text_b):
    vec = TfidfVectorizer(stop_words="english", binary=True)
    matrix = vec.fit_transform([text_a, text_b])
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
    
