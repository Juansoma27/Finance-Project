import requests

HEADERS = {"User-Agent": "Juan Somadinata juan.soma27@gmail.com"}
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

def get_10k_url(cik):
    filing_url = f"https://data.sec.gov/submissions/CIK{cik}.json"
    r = requests.get(filing_url, headers=HEADERS)
    r.raise_for_status()
    company = r.json()
    recent = company["filings"]["recent"]

    filings = []


    for i in range(len(recent["form"])):
        if recent["form"][i] in ["10-K"]:
            form = recent["form"][i]
            date = recent["filingDate"][i]
            accession = recent["accessionNumber"][i] #unique number for one single filing
            doc = recent["primaryDocument"][i]

            accession_clean = accession.replace("-","")
            url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession_clean}/{doc}"

            filings.append((date, url))
            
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

    for date,url in get_10k_url(cik):
        print(date, url)


        
    

       

            