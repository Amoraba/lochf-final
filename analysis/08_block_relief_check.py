"""
08_block_relief_check.py
The lecturer's note (10 Dec): the lecturer could not reproduce Block's 0.34% relief before the order.
On the CFPB search he found 87 of 13,090 closed with relief (about 0.7%) for Block, Inc.
up to 16 Jan 2025. This script states window, company match and denominator, and shows
the counts (not only the shares), for payments-only and for all products, with the
relief split into monetary and non-monetary. Python csv module, no pandas.

    python3 analysis/08_block_relief_check.py ../data/complaints.csv
"""
import csv
import sys
from collections import Counter

PAYMENTS = "Money transfer, virtual currency, or money service"
MON = "Closed with monetary relief"
NONMON = {"Closed with non-monetary relief", "Closed with relief"}
CLOSED = {MON} | NONMON | {"Closed with explanation", "Closed without relief", "Closed"}

# key: (who, scope, window) -> Counter of closed / monetary / nonmonetary
c = Counter()
block_names = Counter()
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        comp = row["Company"]
        if "block" in comp.lower():
            block_names[comp] += 1
        resp = row["Company response to consumer"]
        if resp not in CLOSED:
            continue
        who = "Block, Inc." if comp == "Block, Inc." else "Other companies"
        d = row["Date received"]
        scopes = ["All products"] + (["Payments (money transfer)"] if row["Product"] == PAYMENTS else [])
        windows = []
        if d < "2025-01-16":
            windows.append("before 16 Jan 2025")
        if d <= "2025-01-16":
            windows.append("up to and incl. 16 Jan 2025")
        for s in scopes:
            for w in windows:
                k = (who, s, w)
                c[k + ("closed",)] += 1
                c[k + ("monetary",)] += resp == MON
                c[k + ("nonmonetary",)] += resp in NONMON

print("Company names containing 'block':", dict(block_names))
print("Relief = monetary + non-monetary ('Closed with relief' is the retired pre-2017 code)\n")
print(f"{'who':16} {'scope':27} {'window':28} {'closed':>8} {'mon':>6} {'nonmon':>6} {'relief':>6} {'%':>6}")
for who in ["Block, Inc.", "Other companies"]:
    for s in ["Payments (money transfer)", "All products"]:
        for w in ["before 16 Jan 2025", "up to and incl. 16 Jan 2025"]:
            k = (who, s, w)
            n, m, nm = c[k + ("closed",)], c[k + ("monetary",)], c[k + ("nonmonetary",)]
            pct = (m + nm) / n * 100 if n else 0
            print(f"{who:16} {s:27} {w:28} {n:8,} {m:6,} {nm:6,} {m + nm:6,} {pct:6.2f}")
