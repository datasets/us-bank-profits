# Provenance

`qbp-rows.csv.gz` (sha256 2909873d894370a8bee78388567caab9795ab0c77b5f1620fd47875687dd5cf1): fifteen rows of the sheets "Quarterly Income" and "Balance Sheet" in the FDIC's Time Series Spreadsheets, third quarter 2026, https://www.fdic.gov/quarterly-banking-profile/qbp-time-series-spreadsheets-third-quarter-2026.xlsx, all quarters since 1984, in million dollars as printed. Retrieved 26 December 2026 with User-Agent `DataHub (+https://datahub.io)`. It is a snapshot; the scheduled job updates `data/` only.

Why the unrealized gains and losses start in 2012: the spreadsheet has them from 1994, but until the end of 2011 they do not agree with the FDIC's own chart ("Unrealized Gains (Losses) on Investment Securities", chart data of the same release). The chart starts in 2006, and all 24 quarters from 2006 to 2011 differ: for the third quarter of 2006 the spreadsheet gives a gain of $188 billion and the chart a loss of about $8 billion. From the first quarter of 2012 the two agree in every quarter. The likely reason is that savings institutions filed a different report until March 2012 (FDIC, Notes to Users), so the older rows may compare the market value of one group of banks with the cost of another. Figures before 2006 have no chart to compare with. All the older ones are kept in this snapshot and left out of `data/`.

Insured deposits for the first quarter of 1984 are left out: the spreadsheet has $681 billion there and $1,982 billion a quarter later, and gives no insured share for that quarter.

Licence: the figures are compiled and published by the FDIC, a US federal agency, from the reports banks file with it, and US government works are in the public domain in the United States (https://www.usa.gov/government-copyright). The FDIC's site has no licence statement of its own for these files; this is our reasoning.

Changes made: rows turned into columns with plain names, million dollars into billion, quarters dated by their first day. No figure altered, apart from the two sets left out above.
