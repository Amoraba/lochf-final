"""
07_record_candidates.py
The record: find customers' own words behind the hidden figure. Keeps payment complaints
that were answered on time and "Closed with explanation" and whose consumer gave consent to
publish the narrative, then flags narratives saying the problem was still not fixed.
Rules are fixed in advance (phrase list below) so the selection can be re-run and checked.

    python3 analysis/07_record_candidates.py ../data/kaggle_complaints_narratives.csv

Writes analysis/outputs/record_candidates.csv (Complaint ID, date, sub-product, issue,
matched phrases, narrative). Company names are left out because the firm in this case is unnamed.
"""
import csv
import re
import sys

csv.field_size_limit(10**9)

PAYMENTS = "Money transfer, virtual currency, or money service"
PHRASES = [
    "still not", "still have not", "still haven't", "never received", "not resolved",
    "never resolved", "closed my", "closed the case", "closed the ticket", "form response",
    "generic", "canned", "copy and paste", "automated response", "same response",
    "no one", "nobody", "did not resolve", "didn't resolve", "not been resolved",
    "has not been resolved", "no resolution", "real person", "human",
]
pattern = re.compile("|".join(re.escape(p) for p in PHRASES), re.I)

total = eligible = 0
rows = []
with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["Product"] != PAYMENTS:
            continue
        if row["Timely response?"] != "Yes" or row["Company response to consumer"] != "Closed with explanation":
            continue
        total += 1
        text = row["Consumer complaint narrative"].strip()
        if not text or row["Consumer consent provided?"] != "Consent provided":
            continue
        eligible += 1
        hits = sorted({m.group(0).lower() for m in pattern.finditer(text)})
        if len(hits) >= 2:
            rows.append({
                "complaint_id": row["Complaint ID"],
                "date_received": row["Date received"],
                "sub_product": row["Sub-product"],
                "issue": row["Issue"],
                "n_phrases": len(hits),
                "phrases": "; ".join(hits),
                "chars": len(text),
                "narrative": " ".join(text.split()),
            })

rows.sort(key=lambda r: (-r["n_phrases"], r["chars"]))
out = "analysis/outputs/record_candidates.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ["complaint_id"])
    w.writeheader()
    w.writerows(rows)

print(f"Timely & closed with explanation: {total:,}")
print(f"  with consented narrative:         {eligible:,}")
print(f"  matching 2+ 'not fixed' phrases:  {len(rows):,}  -> {out}")
