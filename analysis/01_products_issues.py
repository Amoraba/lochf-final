"""
01_products_issues.py
Full-file pass over the CFPB Consumer Complaint Database (complaints.csv).

Question (from HUNCH-decision.md): does one product carry far more complaints
than others, and is there a complaint reason that runs across products,
pointing to a process problem rather than a product problem?

Reads every row in chunks (no rows cut) and writes count tables to
analysis/outputs/. Run:
    python3 analysis/01_products_issues.py /path/to/complaints.csv
"""
import sys
from pathlib import Path

import pandas as pd

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "data/complaints.csv")
OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

COLS = ["Date received", "Product", "Issue", "Company response to consumer",
        "Timely response?", "Tags", "Submitted via"]

parts = {k: [] for k in ["prod", "issue", "prod_issue", "prod_resp",
                         "prod_year", "issue_resp", "prod_timely"]}
total = 0

for chunk in pd.read_csv(SRC, usecols=COLS, dtype=str, chunksize=1_000_000,
                         keep_default_na=False):
    total += len(chunk)
    chunk["Year"] = chunk["Date received"].str[:4]
    resp = "Company response to consumer"
    parts["prod"].append(chunk.groupby("Product").size())
    parts["issue"].append(chunk.groupby("Issue").size())
    parts["prod_issue"].append(chunk.groupby(["Product", "Issue"]).size())
    parts["prod_resp"].append(chunk.groupby(["Product", resp]).size())
    parts["prod_year"].append(chunk.groupby(["Product", "Year"]).size())
    parts["issue_resp"].append(chunk.groupby(["Issue", resp]).size())
    parts["prod_timely"].append(chunk.groupby(["Product", "Timely response?"]).size())
    print(f"read {total:,} rows", flush=True)

def combine(key):
    return pd.concat(parts[key]).groupby(level=list(range(parts[key][0].index.nlevels))).sum()

print(f"TOTAL ROWS: {total:,}")

# 1. Product volume and share
prod = combine("prod").sort_values(ascending=False).rename("complaints").to_frame()
prod["share_pct"] = (prod["complaints"] / total * 100).round(2)
prod.to_csv(OUT / "product_counts.csv")

# 2. Outcomes by product (relief = monetary + non-monetary relief)
pr = combine("prod_resp").unstack(fill_value=0)
closed = pr.drop(columns=[c for c in pr.columns if c in ("In progress", "")], errors="ignore").sum(axis=1)
relief = pr.get("Closed with monetary relief", 0) + pr.get("Closed with non-monetary relief", 0)
pr["closed_total"] = closed
pr["relief_pct_of_closed"] = (relief / closed * 100).round(2)
pr["explanation_pct_of_closed"] = (pr.get("Closed with explanation", 0) / closed * 100).round(2)
pr.sort_values("closed_total", ascending=False).to_csv(OUT / "product_outcomes.csv")

# 3. Issues overall and how many products each issue appears in
pi = combine("prod_issue")
issue = combine("issue").rename("complaints").to_frame()
issue["share_pct"] = (issue["complaints"] / total * 100).round(2)
issue["n_products"] = pi.reset_index().groupby("Issue")["Product"].nunique()
issue.sort_values("complaints", ascending=False).to_csv(OUT / "issue_counts.csv")
pi.rename("complaints").to_csv(OUT / "product_issue_counts.csv")

# 4. Outcomes by issue
ir = combine("issue_resp").unstack(fill_value=0)
iclosed = ir.drop(columns=[c for c in ir.columns if c in ("In progress", "")], errors="ignore").sum(axis=1)
irelief = ir.get("Closed with monetary relief", 0) + ir.get("Closed with non-monetary relief", 0)
ir["closed_total"] = iclosed
ir["relief_pct_of_closed"] = (irelief / iclosed * 100).round(2)
ir.sort_values("closed_total", ascending=False).to_csv(OUT / "issue_outcomes.csv")

# 5. Product by year (volume over time)
combine("prod_year").unstack(fill_value=0).to_csv(OUT / "product_by_year.csv")

# 6. Timely response by product
combine("prod_timely").unstack(fill_value=0).to_csv(OUT / "product_timely.csv")

print("done; tables in", OUT)
