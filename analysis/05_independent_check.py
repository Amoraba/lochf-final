"""
05_independent_check.py
Independent recount with Python's built-in csv module (no pandas), so the numbers
do not depend on the tool that produced summary.json.

    python3 analysis/05_independent_check.py ../data/complaints.csv
"""
import csv
import sys
from collections import Counter

PAYMENTS = "Money transfer, virtual currency, or money service"
rows = 0
outcomes, timely = Counter(), Counter()
jan17_block = 0
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    rd = csv.DictReader(f)
    for row in rd:
        rows += 1
        if row["Product"] != PAYMENTS:
            continue
        outcomes[row["Company response to consumer"]] += 1
        if row["Company response to consumer"].startswith("Closed"):
            timely[row["Timely response?"]] += 1
        if row["Date received"].startswith("2025-01-17") and row["Company"] == "Block, Inc.":
            jan17_block += 1
pay = sum(outcomes.values())
closed = sum(v for k, v in outcomes.items() if k.startswith("Closed"))
relief = sum(v for k, v in outcomes.items() if k.startswith("Closed with") and "relief" in k)
print(f"rows {rows:,}; payments {pay:,}; closed {closed:,}; relief {relief:,} ({relief/closed*100:.2f}%)")
print("explanation only", outcomes["Closed with explanation"], f"({outcomes['Closed with explanation']/closed*100:.2f}% of closed)")
print("outcomes", dict(outcomes))
print("Block, Inc. complaints received 17 Jan 2025:", jan17_block)
