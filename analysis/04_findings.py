"""
04_findings.py
Deeper cuts of the payments complaints for the insight register (findings, claims, checks).
Full file read in chunks; same filter and outcome codes as 03_payments_summary.py.

    python3 analysis/04_findings.py ../data/complaints.csv

Writes analysis/outputs/findings_*.csv and prints the numbers used in analysis/INSIGHT_REGISTER.md.
"""
import sys
from pathlib import Path

import pandas as pd

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "data/complaints.csv")
OUT = Path(__file__).resolve().parent / "outputs"
PAYMENTS = "Money transfer, virtual currency, or money service"
RELIEF = {"Closed with monetary relief", "Closed with non-monetary relief", "Closed with relief"}
NO_RELIEF = {"Closed with explanation", "Closed without relief", "Closed"}
MIN_PEOPLE = 3

cols = ["Date received", "Sub-product", "Issue", "Company", "Company response to consumer",
        "Timely response?", "Submitted via", "Tags", "Company public response"]
parts = []
total = 0
for ch in pd.read_csv(SRC, usecols=cols + ["Product"], dtype=str, chunksize=1_000_000, keep_default_na=False):
    total += len(ch)
    parts.append(ch[ch["Product"] == PAYMENTS])
pay = pd.concat(parts, ignore_index=True)
print(f"file rows {total:,}; payments rows {len(pay):,}")

r = pay["Company response to consumer"]
pay["closed"] = r.isin(RELIEF | NO_RELIEF)
pay["relief"] = r.isin(RELIEF)
pay["timely"] = pay["Timely response?"].eq("Yes")
pay["year"] = pay["Date received"].str[:4]
pay["month"] = pay["Date received"].str[:7]
c = pay[pay["closed"]]


def grp(df, by):
    g = df.groupby(by).agg(complaints=("closed", "size"), closed=("closed", "sum"),
                           relief=("relief", "sum"), timely=("timely", "sum"))
    g["relief_pct_of_closed"] = (g["relief"] / g["closed"] * 100).round(2)
    g["timely_pct"] = (g["timely"] / g["complaints"] * 100).round(2)
    return g[g["complaints"] >= MIN_PEOPLE]


# F2 scale: what drove 2025?
y = grp(pay, "year").sort_index()
y.to_csv(OUT / "findings_by_year.csv")
iy = grp(pay, ["year", "Issue"])
iy.to_csv(OUT / "findings_issue_by_year.csv")
print("\n2025 top issues:\n", iy.loc["2025"].sort_values("complaints", ascending=False).head(5))
m = grp(pay[pay["year"].isin(["2024", "2025", "2026"])], "month")
m.to_csv(OUT / "findings_by_month_2024_2026.csv")
print("\nmonths 2024-2026:\n", m[["complaints", "relief_pct_of_closed", "timely_pct"]].to_string())

co = pay.groupby("year")["Company"].agg(lambda s: round(s.value_counts().iloc[0] / len(s) * 100, 2))
print("\nlargest single company's share of the year's payment complaints:\n", co.to_string())
cy = pay[pay["year"] == "2025"]["Company"].value_counts()
print("2025: distinct companies", cy.size, "; top-1 share", round(cy.iloc[0] / cy.sum() * 100, 2),
      "; top-3 share", round(cy.head(3).sum() / cy.sum() * 100, 2))

# January 2025 spike: who and what
j = pay[pay["month"] == "2025-01"]
jc = j["Company"].value_counts()
print("\nJan 2025:", len(j), "complaints; top company share", round(jc.iloc[0] / len(j) * 100, 2), "%; companies", jc.size)
top = j[j["Company"] == jc.index[0]]
print("  top company's Jan 2025 issues:", top["Issue"].value_counts().head(3).to_dict())
print("  top company's Jan 2025 outcomes:", top["Company response to consumer"].value_counts().to_dict())
print("  top company's Jan 2025 by day (top 5):", top["Date received"].value_counts().head(5).to_dict())
print("  top company's Jan 2025 channel:", top["Submitted via"].value_counts().to_dict())
rest = c[(c["year"] == "2025") & (c["Company"] != jc.index[0])]
print("  2025 relief without that company:", round(rest["relief"].mean() * 100, 2), "% of", len(rest), "closed")
allbut = c[~((c["month"] == "2025-01") & (c["Company"] == jc.index[0]))]
print("  all-years relief without that company's Jan 2025 complaints:", round(allbut["relief"].mean() * 100, 2), "% of", len(allbut))
pd.Series({"jan2025_complaints": len(j), "top_company": jc.index[0], "top_company_jan2025": len(top)}).to_csv(OUT / "findings_jan2025_spike.csv")

# F3 misleading total: relief without 2025, and 2025 vs the rest
no25 = c[c["year"] != "2025"]
print("\nrelief % of closed, all years:", round(c["relief"].mean() * 100, 2),
      "| excluding 2025:", round(no25["relief"].mean() * 100, 2),
      "| 2025 only:", round(c[c["year"] == "2025"]["relief"].mean() * 100, 2))

# F6 does 'timely' predict 'fixed'? companies with >=100 payment complaints
comp = grp(pay, "Company")
comp = comp[comp["complaints"] >= 100]
comp.to_csv(OUT / "findings_by_company_min100.csv")
print(f"\ncompanies with >=100 payment complaints: {len(comp)}")
print("correlation timely_pct vs relief_pct (Pearson):", round(comp["timely_pct"].corr(comp["relief_pct_of_closed"]), 3),
      "| Spearman:", round(comp["timely_pct"].rank().corr(comp["relief_pct_of_closed"].rank()), 3))  # Spearman = Pearson on ranks (no scipy)
hi = comp[comp["timely_pct"] >= 99]
print(f"companies at >=99% timely: {len(hi)}; their relief % range {hi['relief_pct_of_closed'].min()}-{hi['relief_pct_of_closed'].max()};"
      f" median {hi['relief_pct_of_closed'].median()}")

# Claim checks
print("\nAI claim (API pull, 2 Dec): 88.9% 'Closed with explanation' -> of all rows:",
      round(r.eq("Closed with explanation").mean() * 100, 2), "| of closed:",
      round(c["Company response to consumer"].eq("Closed with explanation").mean() * 100, 2))
for tag in ["Older American", "Servicemember", "Older American, Servicemember", ""]:
    t = c[c["Tags"] == tag]
    print(f"tag {tag or '(not reported)'}: closed {len(t):,}, relief {round(t['relief'].mean()*100,2)}%")
pr = c.groupby(c["Company public response"].replace("", "(blank)")).agg(n=("relief", "size"), relief_pct=("relief", "mean"))
pr["relief_pct"] = (pr["relief_pct"] * 100).round(2)
pr = pr[pr["n"] >= MIN_PEOPLE].sort_values("n", ascending=False)
pr.to_csv(OUT / "findings_public_response.csv")
print("\npublic response vs relief:\n", pr.to_string())

# Claim 1 (CFPB, Jan 2025 order against Block, Inc.): test what the complaint data can show
blk = pay["Company"].eq("Block, Inc.")
by = pd.concat({"Block, Inc.": grp(pay[blk], "year"), "All other companies": grp(pay[~blk], "year")}, axis=1)
by.to_csv(OUT / "findings_block_vs_rest_by_year.csv")
print("\nBlock vs rest by year (complaints, relief % of closed, timely %):")
for who in ["Block, Inc.", "All other companies"]:
    print(" ", who, by[who][["complaints", "relief_pct_of_closed", "timely_pct"]].to_dict("index"))
pre = pay["Date received"] < "2025-01-16"
for who, mask in [("Block", blk), ("Rest", ~blk)]:
    d = pay[mask & pre]
    print(f"  before 16 Jan 2025, {who}: complaints {len(d):,}, relief {round(d.loc[d.closed,'relief'].mean()*100,2)}%,"
          f" phone share {round(d['Submitted via'].eq('Phone').mean()*100,2)}%")
