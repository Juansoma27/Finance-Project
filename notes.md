# Project Notes

## Terms
- EDGAR - SEC's public filing database, free
- 10-K - annual report, once a year
- Item 1A - risk factor section of a 10-K
- CIK - the SEC's ID number for a company (not ticker)

## Core idea
Companies mostly reuse last year's risk factors.
When they rewrite a lot, usually something's wrong.
Market is slow to notice.

## Limitations
- companies w a cross reference style of 10 K were dropped (GE, Intel, Pfizer): no item 1A heading in the body, only a page number table at the back.

-Survivorship bias( Ticker list are companies that are big now)


20/12/2026
#compute returns for 126 before filing date and after

#check AIG and VISA sim score very low

 big changers (sim < 0.8) lagged market ~7.7%, some might be bugs not real rewrite
- LLY 2025, TGT 2023, BMY 2023, AMGN 2017: section suddenly much shorter that year
- AIG: page headers say "ITEM 1A | Risk Factors" (only grabbed last page)
- todo: check LLY 2024 vs 2025