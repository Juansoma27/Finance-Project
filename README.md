# Lazy Prices: do changes in 10-K risk factors predict stock returns?

!["Image of 6 month excess return average"](images/quintile_returns.png)

## What this is

Companies file an annual report (10-K) every year, and most of them just copy and
paste their Risk Factors section (Item 1A) from the year before. A paper by Cohen,
Malloy and Nguyen (2020) found that when a company does change it a lot, the stock
tends to do worse over the next few months, because investors don't really read these 
reports.

I wanted to see if I could find the same thing myself, using [N] big US companies
from 2014 to 2026.

## How it works

1. get_ciks.py finds each company's SEC ID and the links to its 10-Ks
2. extract_item1a.py downloads each 10-K and cuts out the Risk Factors section
3. build_dataset.py compares each year with the year before and gives it a
   similarity score (1 = same, lower = more changed)
4. get_prices.py and compute_returns.py get stock prices and work out how each stock
   did over the 6 months after the filing, compared to the S&P 500 (SPY)
5. analyze.py and regression.py check if lower similarity goes with worse returns

## Results

I ended up with 808 year to year comparisons.

When I split them into 5 groups, the group that changed the most did about 2.1% worse
than the market over the next 6 months. The other groups were pretty mixed though, so
it's not a clean pattern.

I also ran a regression, controlling for momentum (how the stock did in the 6 months
before) and the year:

similarity(p value):
- All filings: 0.33 (p = 0.011)
- Without filings below 0.8 similarity: 0.64 (p = 0.004)

So less change went with slightly better returns, which is the same direction as the
paper. Momentum also came out positive (0.12, p = 0.005), which is a known effect, so
it was a good sign my data was working properly.

I also tried a second similarity score that only checks which words appear (not how
often), and that one showed basically nothing.

My sample is small and I tried a few different versions, so I'd say the results are
interesting but not proof.

## Problems I ran into

- NVIDIA mentions "Item 1A. Risk Factors" in normal sentences, which confused my
  extractor at first
- Microsoft's 2023 heading came out as "RIS K FACTORS", so I had to ignore spaces
- JPMorgan changed "the Firm" to "JPMorgan Chase" and later "JPMorganChase", which
  made it look like they rewrote everything when they didn't
- Some extractions only grabbed the last part of the section, so I skip sections that
  are much shorter than that company's usual length

## Limitations

- I only used companies that are big today, so companies that failed since 2014 aren't
  included (survivorship bias)
- Some companies like GE, Intel, Pfizer, AIG and Visa had to be dropped because I
  couldn't extract their Risk Factors properly
- About 800 comparisons is small compared to the original paper
- I only compared returns to the market, not a full risk model
- A few extraction errors are probably still in there (like Eli Lilly 2025)

## How to run it

```
pip install -r requirements.txt
python src/build_dataset.py
python src/get_prices.py
python src/compute_returns.py
python src/analyze.py
python src/regression.py
python src/make_chart.py
```

You need to put your own name and email in HEADERS in get_ciks.py and
extract_item1a.py, because the SEC asks for it.

## Ideas for later

- Compare meaning instead of just words (sentence embeddings)
- Check if the changes were positive or negative (sentiment)
- Add more companies, including ones that don't exist anymore

## Reference

Free version: https://www.nber.org/papers/w25084