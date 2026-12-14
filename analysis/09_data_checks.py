"""
09_data_checks.py
Checks asked for in the lecturer's proposal feedback (10 Dec 2026), on the 2 Dec 2026 snapshot:
  1. Record count with a CSV parser and duplicate Complaint IDs.
  2. Every "Company response to consumer" value for payment complaints, with counts,
     so the "closed" set is stated exactly.
  3. The hidden figure with a cutoff by response age: complaints received in the last
     30/60/90 days before the snapshot may still be in progress, so they are excluded
     and counted.
Python csv module, no pandas.

    python3 analysis/09_data_checks.py ../data/complaints.csv
"""
import csv
import sys
from collections import Counter
from datetime import date, timedelta

PAYMENTS = "Money transfer, virtual currency, or money service"
RELIEF = {"Closed with monetary relief", "Closed with non-monetary relief", "Closed with relief"}
CLOSED = RELIEF | {"Closed with explanation", "Closed without relief", "Closed"}
SNAPSHOT = date(2026, 12, 2)
CUTOFFS = {0: SNAPSHOT, 30: SNAPSHOT - timedelta(30), 60: SNAPSHOT - timedelta(60), 90: SNAPSHOT - timedelta(90)}

rows = 0
ids = set()
dupes = 0
resp_values = Counter()
received_after = {k: Counter() for k in CUTOFFS}       # payment rows excluded by each cutoff, by response
hidden = {k: [0, 0] for k in CUTOFFS}                   # [timely & closed, of which explanation only]

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        rows += 1
        cid = row["Complaint ID"]
        if cid in ids:
            dupes += 1
        else:
            ids.add(cid)
        if row["Product"] != PAYMENTS:
            continue
        resp = row["Company response to consumer"]
        resp_values[resp or "(blank)"] += 1
        d = date.fromisoformat(row["Date received"])
        for k, cut in CUTOFFS.items():
            if k and d > cut:
                received_after[k][resp or "(blank)"] += 1
                continue
            if resp in CLOSED and row["Timely response?"] == "Yes":
                hidden[k][0] += 1
                hidden[k][1] += resp == "Closed with explanation"

print(f"1. Records (csv parser): {rows:,}; unique Complaint IDs: {len(ids):,}; duplicates: {dupes:,}\n")
print("2. Company response values, payment complaints:")
for v, n in resp_values.most_common():
    tag = "relief (closed)" if v in RELIEF else "closed, no relief" if v in CLOSED else "NOT closed"
    print(f"   {v:35} {n:8,}  {tag}")
print("\n3. Hidden figure (timely & closed -> explanation only) by cutoff:")
for k, (tc, te) in hidden.items():
    ex = sum(received_after[k].values())
    label = "no cutoff" if k == 0 else f"received on/before {CUTOFFS[k]} ({k} days)"
    print(f"   {label:40} {te:,} of {tc:,} = {te / tc * 100:.2f}%   excluded payment rows: {ex:,}"
          + (f" (in progress: {received_after[k].get('In progress', 0):,})" if k else ""))
