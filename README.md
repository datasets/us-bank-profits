US banks were sitting on $486 billion of paper losses on their bonds at the end of September 2026, up from $327 billion in June. The FDIC says the main reason is that interest rates rose. This dataset has the profits, paper losses, loans and deposits of all US banks insured by the FDIC, every quarter since 1984 (paper losses since 2012).

## What stands out

- **Paper losses are still below their worst.** They were $688 billion in the third quarter of 2022 and $684 billion a year later. The FDIC puts the peak in 2023, because it measures them as a share of what banks own.
- **Banks earned $85 billion in the third quarter of 2026.** The quarter before was a record, at $90 billion. The worst was a loss of $36 billion at the end of 2008.
- **There are 4,205 banks left**, the fewest since the figures start. In 1986 there were 18,083.
- **About half of deposits are insured**: $10.9 trillion of $20.9 trillion. The total includes $1.8 trillion held in offices abroad. Of deposits in the US, 57% are insured.

## What a paper loss is

When interest rates rise, older bonds that pay less are worth less. A bank that keeps them until they are repaid gets its money back, unless the borrower fails to pay. If it has to sell early, the loss becomes real. Silicon Valley Bank sold bonds at a $1.8 billion loss in March 2023; its customers then rushed to withdraw their money and [it failed](https://www.fdic.gov/news/speeches/2023/spmar2723.html).

## Data

- `data/quarterly.csv`: one row per quarter, in billion US dollars. In the `unrealized_gains` columns a number below zero is a paper loss.

## Caveats

- **Paper losses start in 2012 here.** The FDIC's spreadsheet goes back to 1994, but its figures for 2006 to 2011 do not match the FDIC's own chart, which starts in 2006. The older ones cannot be checked that way, so we left all of them out.
- **They cover bonds and similar securities only**, not loans.
- **Not adjusted for inflation**, so older profits look small.
- **Insured deposits are an FDIC estimate.** The limit rose from $100,000 to $250,000, which these figures reflect [from September 2009](https://www.fdic.gov/quarterly-banking-profile/qbp-notes-users-third-quarter-2026.pdf). From the end of 2010 to the end of 2012 some accounts were covered without limit, so the total is higher then and drops in early 2013. We left out the first quarter of 1984, which looks incomplete.
- **Past quarters can be revised** when banks correct their reports.

## Source and licence

Federal Deposit Insurance Corporation (FDIC), [Quarterly Banking Profile](https://www.fdic.gov/quarterly-banking-profile), Time Series Spreadsheets, third quarter 2026, retrieved 26 December 2026. The reason for the rise is from the [FDIC's statement](https://www.fdic.gov/news/speeches/2026/fdic-quarterly-banking-profile-third-quarter-2026). A US government work, [in the public domain](https://www.usa.gov/government-copyright) in the US. We turned the spreadsheet's rows into columns with plain names.

See also [US bank failures](https://datahub.io/core/us-bank-failures) and [US loan delinquency rates](https://datahub.io/core/us-loan-delinquency-rates).

## Upkeep

Updated quarterly: the FDIC publishes about two months after each quarter ends, and a job fetches and checks the figures. Figures quoted here and in the chart text are as of the third quarter of 2026.
