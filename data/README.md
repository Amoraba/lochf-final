# Dataset: source record

The raw file is **not stored in this repository** (5.9 GB; GitHub's limit is 100 MB).
This file records exactly which version was used so it can be re-obtained and verified.

| Field | Value |
|---|---|
| Name | Consumer Complaint Database |
| Publisher | Consumer Financial Protection Bureau (CFPB), United States |
| Landing page | https://www.consumerfinance.gov/data-research/consumer-complaints/ |
| Direct download | https://files.consumerfinance.gov/ccdb/complaints.csv.zip |
| Licence | US federal government work, public domain |
| Snapshot downloaded | 2 December 2026 (server file last modified 2 Dec 2026 10:14 GMT) |
| File | `complaints.csv`, 5,942,945,234 bytes |
| SHA-256 | `c8fc9bdd92fd4863083328b43801370e45904b095cd8b7f25ec4ccb8773be0c7` |
| Rows | 19,579,889 data rows + 1 header row (counted with Python's csv parser) |
| Columns | 15 |

**Columns:** Date received, Product, Sub-product, Issue, Sub-issue, Company public response,
Company, State, ZIP code, Tags, Submitted via, Date sent to company,
Company response to consumer, Timely response?, Complaint ID

**Note:** the CFPB republishes this file daily, so a fresh download will have more rows
than the snapshot above. Counts in this project refer to the 2 Dec 2026 snapshot.

## Second dataset: the record (consumer narratives)

The CFPB removed consumer narratives from its public database in September 2026
("Release 24 – September 2026: Consumers' complaint narratives and complaint data
visualizations have been removed from the database", https://cfpb.github.io/api/ccdb/release-notes.html).
Customers' own words are therefore taken from an earlier public snapshot of the same database.
It is used only for **the record** (located quotes), not as the main table.

| Field | Value |
|---|---|
| Name | Consumer Complaint Database (Kaggle mirror of the CFPB database) |
| Uploader / link | anoopjohny, https://www.kaggle.com/datasets/anoopjohny/consumer-complaint-database |
| Original publisher | Consumer Financial Protection Bureau (CFPB) |
| Licence | CC0: Public Domain (as shown on the Kaggle page) |
| Version | Version 1, expected update frequency "Never" |
| Downloaded | 2 December 2026 |
| File | `complaints.csv` (saved locally as `kaggle_complaints_narratives.csv`), 3,082,455,494 bytes |
| SHA-256 | `46c3e1bf623c9f1276797d5210977e1f3464c49f063d3db46e1f776d77c83a11` |
| Rows | 4,496,055 |
| Columns | 18 (the 15 above plus Consumer complaint narrative, Consumer consent provided?, Consumer disputed?) |
| Date range | 2011-12-01 to 2024-01-04 |
| Rows with a narrative | 1,631,119 |
| Payment complaints ("Money transfer, virtual currency, or money service" + "Money transfers") | 68,225, of which 37,394 have a narrative |
| Link to main table | 1,630,600 of 1,631,119 narrative Complaint IDs (99.97%) also appear in the 2 Dec 2026 CFPB file |

Narratives are redacted by the CFPB (names, dates and numbers appear as XXXX). Each quote
used in this project is located by its Complaint ID.

## To reproduce

1. Download and unzip the file from the direct link above.
2. Put `complaints.csv` in a `data/` folder beside this repository (it is git-ignored).
3. Run: `python3 analysis/01_products_issues.py path/to/complaints.csv`

HUNCH-decision.md is the HUNCH file, the HUNCH md file was before I understood the task


