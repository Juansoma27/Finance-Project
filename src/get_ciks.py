import requests

HEADERS = {"User-Agent": "Juan Somadinata juan.soma27@gmail.com"}
URL = "https://www.sec.gov/files/company_tickers.json"

r = requests.get(URL, headers=HEADERS)
data = r.json() #text to pyt dictionary

#json gives { "0" : {"cik_str" :32000}}


ciks = {}
for i in data.values():
    ciks[i["ticker"]] = str(i["cik_str"]).zfill(10)  #right side first

ticker = input("Enter ticker: ").upper()
if ticker in ciks:
    cik = ciks[ticker]
else:
    print("Ticker not Found")
    exit()

#https://data.sec.gov/submissions/CIK##########.json
filing_url = f"https://data.sec.gov/submissions/CIK{cik}.json"
r = requests.get(filing_url, headers=HEADERS)
company = r.json()

print(company["name"])
recent = company["filings"]["recent"]

for i in range(len(recent["form"])):
    if recent["form"][i] in ["10-K", "10-Q"]:
        form = recent["form"][i]
        date = recent["filingDate"][i]
        accession = recent["accessionNumber"][i] #unique number for one single filing
        doc = recent["primaryDocument"][i]

        accession_clean = accession.replace("-","")
        url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession_clean}/{doc}"

        print(form, date, url)

        