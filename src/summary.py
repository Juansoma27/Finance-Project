import os

tickers = []
with open("tickers.txt") as f:
    for line in f:
        line = line.strip()
        if line != "":
            tickers.append(line.upper())

counts = {}
small = []

for name in os.listdir("data/raw"):
    if name.endswith(".txt"):
        ticker = name.split("_")[0]
        with open("data/raw/" + name, encoding="utf-8") as f:
            text = f.read()

        if ticker not in counts:
            counts[ticker] = 0
        counts[ticker] = counts[ticker] + 1

        if len(text) < 20000:
            small.append((name, len(text)))

print("Companies with nothing saved:")
for t in tickers:
    if t not in counts:
        print(t)


print("Companies with fewer than 13 filings saved:")
for t in sorted(counts):
    if counts[t] < 13:
        print(t, counts[t])


print("Sections under 5000 characters:")
for name, length in sorted(small):
    print(name, length)