# Preparation steps

Script: [`03_payments_summary.py`](03_payments_summary.py), run on 3 Dec 2026 over the **full** `complaints.csv`
(CFPB snapshot of 2 Dec 2026, SHA-256 `c8fc9bdd…be0c7`; see [`data/README.md`](../data/README.md)).
Counts: [`outputs/payments_prep_steps.csv`](outputs/payments_prep_steps.csv).

| Step | Action | Rows before | Rows after | Removed |
|---|---|---|---|---|
| 0 | Full file, every row read in 1M-row chunks | 19,579,889 | 19,579,889 | 0 |
| 1 | Keep `Product == "Money transfer, virtual currency, or money service"` | 19,579,889 | **200,783** | 19,379,106 |
| 2 | For outcome rates only: keep closed complaints | 200,783 | **198,609** | 2,174 |

## The choices behind each step (my decisions)

**Step 1: current payments label only (decision A1).** The CFPB changed its product categories in April 2017.
Payment complaints before that sit under retired labels: "Money transfers" (5,354 rows, 2013–2017) and
"Virtual currency" (18 rows, 2014–2017). They are counted but not used, so every year is compared under one
category definition. The 5,372 rows left out are 2.6% of all payment complaints. Prepaid cards (24,750) are a
separate product and are not included.

**Step 2: closed complaints only for outcome rates (decision B1).** The base for relief and explanation rates is
complaints with a closed code. Removed from the base: "In progress" (1,563, still open) and "Untimely response"
(611, never answered in time). Volumes and the timely rate still use all 200,783 rows.

| Counts as relief | Counts as no relief | Not an outcome (excluded) |
|---|---|---|
| Closed with monetary relief (12,276); Closed with non-monetary relief (7,880); Closed with relief (0 in payments) | Closed with explanation (178,453); Closed without relief (0); Closed (0) | In progress (1,563); Untimely response (611) |

**Breakdowns kept (decision C): all six.** Year, issue, sub-product, channel, tag and state, each for a later part
of the brief (scale finding, insight register, the hunch about products, accessibility, vulnerable customers,
regional difference).

## Privacy

Any group with fewer than 3 complaints is withheld (`null`, marked `suppressed`). Withheld in this run:
channel "Email", and states "FM" and "MH".

## Output

[`summary.json`](../summary.json) at the repository root. The pages read this file, never the raw rows.
It records the file, filter, period, outcome codes and privacy rule with the numbers.

## Reconciliation with earlier outputs

| Number | `summary.json` | Earlier output | Match |
|---|---|---|---|
| Payment complaints | 200,783 | `product_counts.csv`: 200,783; CFPB website: 200,783 | Yes |
| Closed complaints | 198,609 | `product_outcomes.csv` closed_total: 198,609 | Yes |
| Relief, % of closed | 10.15% | `product_outcomes.csv`: 10.15% | Yes |
| Outcome codes sum to all rows | 200,783 | — | Yes |
