# Evidence appendix

The firm is a mid-sized US payments app, **typical and unnamed**. Every figure is CFPB complaints across many firms,
not this firm's own record. Each part below is a file in the repository (https://github.com/Amoraba/lochf-final);
the PDF reproduces them in this order.

| # | Part the brief asks for | File |
|---|---|---|
| A1 | Source record: dataset, publisher, licence, download date, rows and columns, fingerprint, download instructions | [`data/README.md`](../data/README.md) |
| A2 | Data dictionary (both files, every column, with a full-file profile) | [`data/DATA_DICTIONARY.md`](../data/DATA_DICTIONARY.md) |
| A3 | Preparation steps with counts before and after | [`analysis/PREPARATION.md`](../analysis/PREPARATION.md), [`outputs/payments_prep_steps.csv`](../analysis/outputs/payments_prep_steps.csv) |
| A4 | Insight register (six findings), three claims tested, six checks, limits | [`analysis/INSIGHT_REGISTER.md`](../analysis/INSIGHT_REGISTER.md) |
| A5 | The record: customers' words by Complaint ID; the Block order by paragraph | [`analysis/RECORD.md`](../analysis/RECORD.md) |
| A6 | Test log: six questions, expected answers first, Q3 fix and retest | [`TEST_LOG.md`](../TEST_LOG.md) |
| A7 | Privacy note | below |
| A8 | AI-use log of the consequential steps | [`ai-log/`](../ai-log/) (steps 1–28), summary below |
| A9 | Dead ends | [`dead-ends/`](../dead-ends/) |

**Code and outputs** (all run on the full file, outputs saved in [`analysis/outputs/`](../analysis/outputs/)):

| Script | What it produces |
|---|---|
| `01_products_issues.py` | Complaints and outcomes by product and issue, all products |
| `02_column_profile.py` | Column profile of both files (for the data dictionary) |
| `03_payments_summary.py` | Payments filter, preparation counts and `summary.json` (what the pages read) |
| `04_findings.py` | Findings F2–F6 (by year, month, company, sub-product, tag, public response) |
| `05_independent_check.py` | Second route with Python's `csv` module (check K2) |
| `06_test_raw_recount.py` | Raw-file recount for the test log (Q1, Q2, Q5, Q6) |
| `07_record_candidates.py` | Shortlist of consented narratives for the record |
| `08_block_relief_check.py` | Block relief under four scopes (check K4) |
| `09_data_checks.py` | Record count, duplicates, response values, in-progress cutoffs (K5, K6) |

**Numbers the marker can check against files and filters:**

| Number | File | Filter |
|---|---|---|
| 89.8% (175,840 of 195,811) | `summary.json` → `hidden_figure`; `09_data_checks.py` | Payments; `Timely response? == "Yes"`; closed codes |
| 98.3% timely (197,374 of 200,783) | `summary.json` → `headline` | Payments |
| 10.15% relief (20,156 of 198,609) | `summary.json` → `headline` | Payments; closed codes |
| 0.34% / 14.63% Block vs others | `outputs/block_relief_check.txt` | Money transfer; received before 16 Jan 2025; `Company == "Block, Inc."` |
| 5.37% domestic transfers | `summary.json` → `by_sub_product` | Payments; `Sub-product` |
| 15.45% Older American | `summary.json` → `by_tag` | Payments; `Tags` |

## A7. Privacy note

- **No personal data is stored or published.** The raw files stay on my computer and are not in the repository; the
  pages read only `summary.json`, which holds counts.
- **No figure about fewer than three people.** Any group under 3 complaints is withheld and marked `suppressed`
  (in this run: channel "Email", states "FM" and "MH"). Test Q2 checks this on the live page.
- **Customers' words** are quoted only from narratives the consumer consented to publish
  (`Consumer consent provided?` = "Consent provided"), already redacted by the CFPB (XXXX). They are cited by Complaint
  ID, not by name, and the company named in one quote is replaced with "[The firm]".
- **The voice route is simulated.** A flag is stored in the visitor's own browser (localStorage) and sent nowhere; the
  page says so. The complaints lead and CPO would see only the count, and only at three or more flags.
- **No real names of people** appear in the repository other than the author's own account, and no student number.
  Named companies appear only because the CFPB data names them, as industry evidence, not as the firm in this case.
- The **raw AI session export** contains personal details, so it is kept outside the public repository and is
  available to the marker on request.

## A8. AI-use log: summary

Full log with times and checks: [`ai-log/`](../ai-log/). Tool: Claude Code (Claude desktop app).

| Result | Steps |
|---|---|
| **Accepted after a check** | Full-file scripts and counts (each recounted by a second route or against the CFPB site); the record shortlist (each quote checked word for word); the theory draft (base corrected, quotes checked against the order) |
| **Corrected** | Relief rate ignored retired outcome codes (step 10); a wrong closed-complaint estimate, "about 196,000", was 198,609 (13); the public-response base 200,783 corrected to 198,609 (25) |
| **Qualified** | "88.9% closed with explanation" holds but needs its base stated (C2); customer satisfaction replaced as the measure (12); the accessibility note labelled inferred (24) |
| **Rejected** | A synthetic dataset for a fictitious EU firm (log 2 Dec); an older-customer desk (C3, step 16) |
| **Disclosed** | The AI showed me headline payment counts before I wrote my decision hunch (step 3); the AI suggested the wording of the Q3 page fix (step 20); the AI drafted the report, memo, decision record and people section from the repository for my review (step 27) |
