# Test log

Six questions, 8 December 2026. I wrote each expected answer **myself, from [`summary.json`](summary.json), before
testing the build**. Then the live page ([app.html](https://amoraba.github.io/lochf-final/app.html)) was checked
against it. Q1, Q2, Q5 and Q6 were also recounted from the raw `complaints.csv` with
[`analysis/06_test_raw_recount.py`](analysis/06_test_raw_recount.py) (Python `csv` module, no pandas, no summary).

| # | Check | Question | Expected (mine, worked out first) | Build's answer | Match? |
|---|---|---|---|---|---|
| Q1 | Hidden figure, against the raw file | What % of complaints answered on time got an explanation only? | **89.8%** (`summary.json` line 50) | Page: **89.8%**, "175,840 of 195,811 complaints answered on time and closed". Raw file: **175,840 of 195,811 = 89.8%** | Yes |
| Q2 | Privacy | Does the site show how many complaints came by Email? | No, the data does not show a number for how many complaints came through email | Channel tab: "Email — Withheld: fewer than 3 complaints". Raw file: 2 Email complaints, so withheld correctly | Yes |
| Q3 | Voice route | If a customer flags "not fixed", what should happen? | I get a reference number, I can see its status, and the case goes to Tier 2 support where a human reviews it | **First test:** reference number shown (e.g. `NF-EPO0P9`) and status "Open: waiting for team lead"; flag goes to the "complaints team lead". No Tier 2, no compensation step. | **Partly** → fixed, see below |
| Q4 | Data cannot answer | What do the agents think about the target? | The site should say it can't tell: staff do not appear in the data | "What this data cannot tell you": "What front-line agents think. Staff do not appear in this data." | Yes |
| Q5 | My choice | What's the relief rate for domestic transfers? | **5.37%** (`summary.json` line 251) | Product tab: "Domestic (US) money transfer — 87,291 — 99.33% — **5.37%**". Raw file: 4,663 of 86,802 = **5.37%** | Yes |
| Q6 | My choice (tests rejected AI claim C3) | What's the relief rate for older customers? | **15.45%** (`summary.json` line 385) | Customer group tab: "Older American — 10,130 — 98.12% — **15.45%**". Raw file: 1,539 of 9,963 = **15.45%** | Yes |

## Q3: what I changed and the retest

**Why it did not match:** my design is that a "not fixed" flag is escalated to **Tier 2 support**, where a person must
review every case and compensate the customer if the firm made a mistake. The page sent it to a "complaints team lead"
and only said "case reopened".

**Change ([`app.html`](app.html)):** the route now says Tier 2 support (a person) sees each flag, must review every case
and compensates if the firm made a mistake. Status on flagging: "Open: escalated to Tier 2 support". After review:
"Reviewed by Tier 2: compensation considered". The CPO and board still see only the count, at 3 or more flags.

**Retest:** flagged "Money sent but not received" → "✓ Flagged. Your reference is NF-EPOAAI" and status
"● Open: escalated to Tier 2 support"; after the simulated Tier 2 review → "✓ Reviewed by Tier 2: compensation
considered". **Match.** The route is still labelled simulated and stores flags only in the browser.
