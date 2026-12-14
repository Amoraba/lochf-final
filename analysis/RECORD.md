# The record: who speaks, in their own words

Customers' quotes chosen by me from a shortlist of 7: R1–R4 on 10 December 2026, R5–R7 added on 14 December 2026; the shortlist came from
[`07_record_candidates.py`](07_record_candidates.py) (816 candidates in [`outputs/record_candidates.csv`](outputs/record_candidates.csv)).

**Labels:** *observed* = words as published; *inferred* = a need I read from them.

## Customers (observed)

**Source:** consumer complaint narratives, CFPB Consumer Complaint Database, Kaggle CC0 copy (to 4 Jan 2024; see
[`data/README.md`](../data/README.md)). Each one is a payment complaint (`Product` = "Money transfer, virtual currency, or
money service") that was **answered on time** and **closed with explanation**: the group behind the hidden figure (89.8%).
Each was published only because the consumer consented (`Consumer consent provided?` = "Consent provided").
Personal details were redacted by the CFPB (XXXX). Quotes come from a different snapshot from the figures.

| # | Complaint ID | Received | Sub-product · Issue | Their words | What it shows |
|---|---|---|---|---|---|
| R1 | 4353633 | 5 May 2021 | Mobile or digital wallet · Unauthorized transactions or other transaction problem | "they reply back by saying that the issue has been resolved but it was never resolved" | **Closed is not fixed**: the hidden figure in one line. |
| R2 | 5290733 | 6 Mar 2022 | Domestic (US) money transfer · Fraud or scam | "[The firm] closed the case 2 hrs after I filed the complaint, It is obvious that on they just automatically are closing cases with out investigating anything" | **Speed over fixing**: what a speed target can reward (metric gaming). |
| R3 | 3220740 | 23 Apr 2019 | Virtual currency · Money was not available when promised | "Eventually they said they "escalated the complaint" but I never heard back and nothing was fixed" | **Escalation without an owner**: why Tier 2 must be a named person who reviews every case. |
| R4 | 2782700 | 15 Jan 2018 | Virtual currency · Other service problem | "Keep on receiving the same automated responses and instructions, despite me continually telling them that they don't apply in my case" | **Form replies**: why a person, not a template, reviews a "not fixed" flag. |
| R5 | 4865418 | 1 Nov 2021 | Virtual currency · Money was not available when promised | "I have contacted "support" dozens of times and only get canned automated responses and never can speak to a human" | **No person to reach**: why every flag goes to a named person, and the reference can be quoted by phone. |
| R6 | 7230615 | 10 Jul 2023 | Mobile or digital wallet · Unauthorized transactions or other transaction problem | "recieved a boilerplate response from Account Services that my account had been deactivated" | **Escalated, then a template**: a Block, Inc. complaint (the published case) from before the order, matching ¶18's "form response". |
| R7 | 7568041 | 18 Sep 2023 | International money transfer · Money was not available when promised | "[The firm] kept telling me someone will call me to update me with status. NO ONE calls you back" … "This process is broken" | **Status only by promise**: why the customer sees the status of a flag themselves, without waiting for a call. In the customer's own words, a process problem. |

**Editing, stated:** "[The firm]" replaces the company's name in R2 and R7 ("Wells" in R7), because the firm in this case is typical and unnamed.
The CFPB text splits some words and quote marks ("do n't", `" escalated the complaint ''`, `" support ''`); these are shown as "don't",
"escalated the complaint" and "support". Spelling is otherwise as published ("with out", "recieved"). In R7, "…" marks
two sentences left out between the two quoted lines. Every quote is checked word for word against the
narrative by Complaint ID.

**Need (inferred):** customers need the problem fixed, or a real review by a person, not only a fast reply.

## The regulator (observed)

**Source:** CFPB Consent Order, *In the Matter of Block, Inc.*, File No. 2025-CFPB-0001, filed 16 Jan 2025
([PDF](https://files.consumerfinance.gov/f/documents/cfpb_block-inc-consent-order_2025-01.pdf)). Block is the published case, not the firm.

| ¶ | Page | Words |
|---|---|---|
| 18 | 16 | responses were "often a form response that did not directly respond to the consumers' individual issues" |
| 22 | 17 | "Even for consumers who were able to reach Respondent to provide Notices of Error, Respondent delayed or avoided investigations" |
| 117 | 56 | redress to affected consumers "is not to exceed $120 million" |
| 126 | 61 | "Respondent must pay a civil money penalty of $55 million to the Bureau" |

## The missing voice

**Front-line complaints agents** do not speak anywhere in this record or the data. Their need (a target they can meet by
fixing problems, with time and authority to do so) is **inferred**, and that they are measured on answering on time is
**my assumption** for a typical firm (see [`CASE.md`](../CASE.md)).
