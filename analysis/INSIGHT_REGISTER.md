# Insight register, claims tested, checks, limits

**Decision under test** ([`CASE.md`](../CASE.md)): replace the complaints team's "timely response" target with a
resolution target. Seat: Chief Product Officer, typical unnamed US money-transfer firm.

**Base for every number:** `complaints.csv` (CFPB, snapshot 2 Dec 2026, SHA-256 `c8fc9bdd…be0c7`), full file
(19,579,889 rows), filter `Product == "Money transfer, virtual currency, or money service"` (200,783 rows).
Relief rates use closed complaints only (198,609); see [`PREPARATION.md`](PREPARATION.md).
Scripts: [`03_payments_summary.py`](03_payments_summary.py), [`04_findings.py`](04_findings.py),
[`05_independent_check.py`](05_independent_check.py). Outputs in [`outputs/`](outputs/).

**Labels:** *observed* = what the data records; *claimed* = what a person, firm, regulator or AI said;
*inferred* = what I conclude.

Named companies below appear because the CFPB data names them. They are industry evidence, not the firm in this case.

## Insight register

| # | Question | Answer (number) | File and filter | How checked | Label | What it changes in the decision |
|---|---|---|---|---|---|---|
| F1 | **Hidden figure.** When the firm meets its "timely" target, is the problem fixed? | Of 195,811 complaints answered on time and closed, **175,840 (89.8%) got an explanation only**. | `summary.json` → `hidden_figure`; payments filter + `Timely response? == "Yes"` + closed codes | Recomputed with Python's csv module (K2): 178,453 explanation-only of 198,609 closed, same codes | Observed | The current target is met almost every time, yet says nothing about whether customers were helped. This is the figure the page shows. |
| F2 | **Only scale reveals.** Is complaint volume steady over time? | No. **January 2025: 49,743 payment complaints** (about 1,300 a month in 2024). **61.3% were about one company** (Block, Inc.), **12,644 on a single day, 17 Jan 2025**, the day after the CFPB's order against Block (16 Jan 2025). Relief that month: **0.57%**. | `outputs/findings_by_month_2024_2026.csv`, `findings_jan2025_spike.csv`; payments filter, `Date received` month | Block count on 17 Jan 2025 recounted with csv module: 12,644 (K2) | Counts observed; the link to the order is **inferred** (the data has no "reason for filing") | One event can swamp a year's figures. Any new target must be read by month and by cause, or a single surge will distort it. |
| F3 | **Corrects a misleading total.** Is 10.15% relief the typical outcome? | No. One company holds **29.3% of all payment complaints (58,726)** and gave relief in **0.05%** of them. **Without it, relief is 14.38%**. Other companies' relief in 2026: **21.62%**. | `outputs/findings_by_company_min100.csv`, `findings_block_vs_rest_by_year.csv`; payments filter, closed codes | Totals reconcile: 20,156 relief of 198,609 closed (summary, script 01 and csv recount agree) | Observed | The industry average hides that most firms fix 14–22% of cases. A 10% figure would set a target too low. |
| F4 | Does a high "timely" rate predict a high relief rate across firms? | Barely. Across **75 companies with 100+ payment complaints**, the rank correlation is **0.25**. **44 of them are ≥99% timely**, and their relief ranges from **0% to 33.2%** (e.g. Early Warning Services 99.98% timely, 0% relief; PayPal 99.95% timely, 33.22% relief). | `outputs/findings_by_company_min100.csv`; payments filter, companies with ≥100 complaints | Spearman computed as Pearson on ranks; checked the four extreme rows by eye in the CSV | Observed (numbers); inferred (meaning) | "Timely" cannot tell a firm that fixes problems from one that does not. This is the core reason to change the target. |
| F5 | Does the product matter (my hunch)? | Yes. **Domestic transfers: 99.33% timely, 5.37% relief** (87,291 complaints). Mobile or digital wallet: 98.53% timely, 15.14% relief. | `summary.json` → `by_sub_product`; payments filter, `Sub-product` | Sub-product counts sum to 200,783 | Observed | The process problem is sharpest in domestic transfers. A first pilot of the new target should start there. |
| F6 | Who gets helped more often? | **Older Americans 15.45%** relief vs **9.63%** where no tag is reported. **Phone 12.83%** vs **web 9.97%**. 94.1% of complaints come by web. | `summary.json` → `by_tag`, `by_channel`; payments filter, `Tags`, `Submitted via` | Tag counts sum to 200,783 | Observed; tags are self-reported, so tagged groups are a lower bound | The new target should be reported by channel and tag, so a gain for web users is not hiding a loss for phone or older customers. |

## Three claims tested

| # | Claim and source | Verdict | The count that settles it | What it changes |
|---|---|---|---|---|
| C1 | **Regulator.** The CFPB said Block used "intentionally shoddy investigation practices" to close reports of unauthorized transactions in the company's favor ([CFPB press release, Jan 2025](https://www.consumerfinance.gov/about-us/newsroom/cfpb-orders-operator-of-cash-app-to-pay-175-million-and-fix-its-failures-on-fraud); order: [consent order PDF](https://files.consumerfinance.gov/f/documents/cfpb_block-inc-consent-order_2025-01.pdf)). | **Holds** for outcomes; **can't tell** for intent | Before 16 Jan 2025, Block closed 6,980 payment complaints with **0.34% relief**, against **14.63%** for all other companies. Timely rate 99–100% each year. The data cannot show intent. | A firm can be fully "timely" and still be found by the regulator to be closing cases in its own favor. That is exactly the risk of keeping the current target. |
| C2 | **AI** (this session, 2 Dec, from the CFPB API): "88.9% of payment complaints are 'Closed with explanation'." | **Holds**, with a base caveat | 178,453 of 200,783 rows = **88.88%**. Of closed complaints only: **89.85%**. | None to the picture. It shows why every rate must state its base. |
| C3 | **AI** (this session): older customers are underserved, so the firm needs a dedicated older-customer desk. | **Does not hold** on outcomes | Older American relief **15.45%** (9,963 closed) vs **9.63%** for untagged (174,133 closed). | The older-customer desk loses its case as the main decision. Older customers stay in view as a reported segment (F6), not the target of the change. |

## Checks

| # | Number checked | Method | Independent of the tool? | Result |
|---|---|---|---|---|
| K1 | 200,783 payment complaints | Compared with the CFPB's public website count (2 Dec 2026) | **Yes**: a published figure from outside my code | Match (200,783) |
| K2 | 200,783 rows; 198,609 closed; 20,156 relief (10.15%); 178,453 explanation-only; 12,644 Block complaints on 17 Jan 2025 | Recounted with Python's built-in `csv` module, no pandas ([`05_independent_check.py`](05_independent_check.py)) | **Yes**: a different parser and method | All match |
| K3 | Relief 10.15%, closed 198,609 | Reconciled `summary.json` (script 03) with `product_outcomes.csv` (script 01) and the outcome codes summing to 200,783 | No (same tool family) | Match |

## What the data cannot tell me

- **Whether a problem was actually fixed.** "Relief" is the company's own coding. An explanation can be the right answer, and relief can be partial.
- **Customer satisfaction.** There is no satisfaction field; "Consumer disputed?" was dropped in 2017.
- **How long resolution took.** There is no "date resolved", only the date the complaint was sent to the company.
- **Why people filed.** The January 2025 surge lines up with the CFPB order, but the data has no reason for filing.
- **My firm's own figures.** The firm is typical, so these are industry complaints to the regulator. A real firm would also need its internal complaints, which are far more numerous.
- **Front-line agents' views.** Staff do not appear anywhere in the data.
- **Whether redress was paid.** The Block order says consumers did not need to file to get redress, so redress may sit outside these outcome codes (Block's 2026 relief is still 0.03%).
