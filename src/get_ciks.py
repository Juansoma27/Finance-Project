import requests
import time

HEADERS = {"User-Agent": "Juan Somadinata juan.soma27@gmail.com"}
START_DATE = "2014-01-01"
URL = "https://www.sec.gov/files/company_tickers.json"


def get_ticker_cik_map():
    r = requests.get(URL, headers=HEADERS)
    r.raise_for_status()
    data = r.json() #text to pyt dictionary

    #json gives { "0" : {"cik_str" :32000}}


    ciks = {}
    for i in data.values():
        ciks[i["ticker"]] = str(i["cik_str"]).zfill(10)  #right side first
    return ciks

    
#https://data.sec.gov/submissions/CIK##########.json

def collect_10ks(block, cik):
    found = []
    for i in range(len(block["form"])):
        if block["form"][i] == "10-K":
            date = block["filingDate"][i]
            if date < START_DATE:
                continue
            accession = block["accessionNumber"][i]
            doc = block["primaryDocument"][i]
            accession_clean = accession.replace("-", "")
            url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession_clean}/{doc}"
            found.append((date, url))
    return found


def get_10k_url(cik):
    filing_url = f"https://data.sec.gov/submissions/CIK{cik}.json"
    r = requests.get(filing_url, headers=HEADERS)
    r.raise_for_status()
    company = r.json()

    filings = collect_10ks(company["filings"]["recent"], cik)

    for extra in company["filings"]["files"]:
        if extra["filingTo"] < START_DATE:
            continue
        extra_url = "https://data.sec.gov/submissions/" + extra["name"]
        r = requests.get(extra_url, headers=HEADERS)
        r.raise_for_status()
        block = r.json()
        more = collect_10ks(block, cik)
        for item in more:
            filings.append(item)
        time.sleep(0.2)

    filings.sort()
    return filings

if __name__ == "__main__":
    ciks = get_ticker_cik_map()
    ticker = input("Enter ticker: ").upper()

    if ticker in ciks:
        cik = ciks[ticker]
    else:
        print("Ticker not Found")
        exit()

    for date, url in get_10k_url(cik):
        print(date, url)