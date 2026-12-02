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

## To reproduce

1. Download and unzip the file from the direct link above.
2. Put `complaints.csv` in a `data/` folder beside this repository (it is git-ignored).
3. Run: `python3 analysis/01_products_issues.py path/to/complaints.csv`
