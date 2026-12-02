# Data dictionary

Two files are used (see [README.md](README.md) for source, licence and fingerprints):

- **Main table**: CFPB Consumer Complaint Database, snapshot of 2 Dec 2026, `complaints.csv`,
  **19,579,889 rows × 15 columns**. Used for every number in this project.
- **The record**: Kaggle CC0 mirror of the same database to 4 Jan 2024, `kaggle_complaints_narratives.csv`,
  **4,496,055 rows × 18 columns**. Used only for customers' own words (located by Complaint ID).

**Definitions** are quoted or closely paraphrased from the CFPB field reference
(https://cfpb.github.io/api/ccdb/fields.html, read 2 Dec 2026). The three narrative-era columns are no
longer in that reference; their definitions come from the Kaggle page and the observed values.
**Counts, blanks and values** were computed over the full files by
[`analysis/02_column_profile.py`](../analysis/02_column_profile.py)
(outputs: `analysis/outputs/column_profile_main.csv`, `column_profile_kaggle.csv`).
"Blank" counts empty cells and the literal values `None` and `N/A`.

## Main table: 15 columns

| # | Column | Type | Definition (CFPB) | Blank (main) | Distinct | Observed values / range | Quirks that matter for analysis |
|---|---|---|---|---|---|---|---|
| 1 | **Date received** | date | The date the CFPB received the complaint | 0 | 5,478 days | 2011-12-01 to 2026-12-01 | Volume rises steeply: 2.73M in 2024, 5.44M in 2025, 6.90M in 2026 (to 1 Dec). Compare periods by rate, not raw count. |
| 2 | **Product** | category | The type of product the consumer identified in the complaint | 0 | 21 | Top: Credit reporting or other personal consumer reports (13,877,551); Credit reporting, credit repair services, or other personal consumer reports (2,163,768); Debt collection (1,250,572) | **Categories were renamed over time.** Credit reporting appears under 3 labels (16,181,745 combined, 82.6%); payments under "Money transfer, virtual currency, or money service" (200,783), "Money transfers" (5,354) and "Virtual currency" (18). Group labels before comparing products. |
| 3 | **Sub-product** | category | The type of sub-product the consumer identified; not all Products have Sub-products | 235,275 (1.2%) | 87 | Top: Credit reporting (15,969,147); I do not know (525,765) | "I do not know" is a real answer, not a blank. |
| 4 | **Issue** | category | The issue the consumer identified; possible values depend on Product | 6 | 180 | Top: Incorrect information on your report (9,036,837); Improper use of your report (3,725,276) | Same issue can have near-duplicate wordings across eras (e.g. "…a company's investigation…" vs "…a credit reporting company's investigation…"). An issue appearing in many products can still be concentrated in one. |
| 5 | **Sub-issue** | category | The sub-issue; depends on product and issue; not all Issues have Sub-issues | 954,515 (4.9%) | 273 | Top: Information belongs to someone else (5,889,386) | |
| 6 | **Company public response** | category | The company's optional public-facing response, chosen from a pre-set list | 8,732,699 (44.6%) | 12 | "Company has responded to the consumer and the CFPB and chooses not to provide a public response" (10,474,495); "Company believes it acted appropriately as authorized by contract or law" (248,101); 9 other set phrases, each under 55,000 | Pre-set list, not free text: it is the firm's **claimed** position, not its own words. 97.0% of filled values (10,526,968 of 10,847,190) are one of the two "chooses not to provide a public response" phrases. |
| 7 | **Company** | category | The company the complaint is about | 0 | 8,241 | TransUnion (5,411,975); Equifax (5,204,239); Experian (4,900,951); Bank of America (192,899); JPMorgan Chase (181,616) | The three credit bureaus hold 79.3% of all complaints. Firm names are as the CFPB records them. |
| 8 | **State** | category | State of the consumer's mailing address | 64,182 (0.3%) | 64 | TX (2,746,201); FL (2,690,735); CA (1,918,589) | Includes territories and military codes. |
| 9 | **ZIP code** | text | Consumer's mailing ZIP; 5 digits unless the area has fewer than 20,000 people, then 3 digits (e.g. `641XX`), otherwise not published | 4,069 | 37,361 | e.g. 85379, 641XX | Privacy-masked by design; do not report figures for areas so small they could identify people. |
| 10 | **Tags** | category | Supports searching: "Older American" = submitter reports age 62+; "Servicemember" = active duty, National Guard, Reservist, veteran or retiree, or their spouse/dependent | 18,734,961 (95.7%) | 4 | Servicemember (535,470); Older American (248,364); Older American, Servicemember (61,094) | **Blank does not mean "not older / not a servicemember"**: it means not reported. Treat tagged groups as a lower bound. |
| 11 | **Submitted via** | category | How the complaint was submitted to the CFPB | 0 | 6 | Web (18,937,796); Referral (281,630); Phone (223,015); Postal mail (111,381); Fax (25,644); Email (423) | 96.7% web: an accessibility lens (who uses phone or post?). |
| 12 | **Date sent to company** | date | The date the CFPB sent the complaint to the company | 0 | 5,427 days | 2011-12-01 to 2026-12-01 | Minus Date received = CFPB routing delay. There is **no "date resolved"** column. |
| 13 | **Company response to consumer** | category | How the company responded, e.g. "Closed with explanation" | 21 | 8 | Closed with explanation (12,127,282); Closed with non-monetary relief (6,510,130); In progress (637,286); Closed with monetary relief (227,541); Untimely response (36,847); Closed without relief (17,867); Closed (17,611); Closed with relief (5,304) | **Mixes current and retired categories**: "Closed with relief", "Closed without relief" and "Closed" are older codes. "In progress" and "Untimely response" are not outcomes. Relief rates must state which codes count as relief and which are excluded. |
| 14 | **Timely response?** | yes/no | Whether the company gave a timely response | 0 | 2 | Yes (19,464,416, 99.4%); No (115,473) | Measures speed of response, **not** whether the problem was fixed. |
| 15 | **Complaint ID** | number | The unique identification number for a complaint | 0 | 19,579,889 (all unique) | e.g. 7968391 | Join key to the record file. |

## Record file: 3 extra columns (Kaggle snapshot to Jan 2024)

The Kaggle file has the same 15 columns plus these three. All three were removed from the CFPB's public
database (narratives in September 2026).

| Column | Type | Definition | Blank | Observed values | Quirks |
|---|---|---|---|---|---|
| **Consumer complaint narrative** | free text | The consumer's own description of the complaint, published only with their consent | 2,864,936 (63.7%) | 1,631,119 narratives | Redacted by the CFPB: names, dates and account numbers appear as `XXXX`, amounts as `{$900.00}`. Some are copy-paste templates (e.g. Fair Credit Reporting Act letters), so a narrative is not always the consumer's own wording. These are **claimed**, not observed. |
| **Consumer consent provided?** | category | Whether the consumer agreed to publish their narrative | 914,488 (20.3%, incl. N/A) | Consent not provided (1,747,811); Consent provided (1,631,893); N/A (760,173); Other (193,881); blank (154,315) | "Consent provided" (1,631,893) closely matches narratives present (1,631,119). Only consented narratives may be quoted. |
| **Consumer disputed?** | category | Whether the consumer disputed the company's response | 3,727,700 (82.9%, mostly N/A) | No (619,977); Yes (148,378) | The CFPB stopped collecting this in 2017, so it is N/A for later complaints. Do not compare across that break. |

## Evidence labels used in this project

- **Observed**: what these columns record (counts, dates, categories, outcomes).
- **Claimed**: what people or firms wrote (narratives, company public responses).
- **Inferred**: what this project concludes from the two.
