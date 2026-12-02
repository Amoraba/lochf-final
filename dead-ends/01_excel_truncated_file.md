# Dead end 1: opening the full file in Excel (2 Dec 2026)

**What I tried:** opening `complaints.csv` (CFPB, 5.9 GB) in Excel to look at the data and filter
to payment complaints.

**What happened:**
- Excel loaded only **1,048,576 rows**, its maximum, and showed a "Possible Data Loss" warning.
  The file has **19,579,889** rows, so Excel showed about 5% of it without saying how much was missing.
- Filtering Product to "Money transfer, virtual currency, or money service" showed
  **3,645 of 1,048,575 records**.
- The true number of payment complaints in the full file is **200,783**, confirmed two ways:
  Python's csv parser on the full file, and the CFPB public website/API.

| Source | Payment complaints |
|---|---|
| Excel (truncated) | 3,645 |
| Python, full file | 200,783 |
| CFPB website (independent) | 200,783 |

**Why I abandoned it:** working in Excel would have cut rows without saying so. The brief says to switch
route rather than cut rows, so all analysis runs in Python over the full file (`analysis/`).
I closed Excel without saving, because saving would have overwritten the CSV with the truncated rows.

**What it taught me:** a tool can return a confident but wrong total. Every count in this project
now states the file, the filter and the row total it was computed from.
