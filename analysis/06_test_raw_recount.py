"""
06_test_raw_recount.py
Test log support: recount the hidden figure (Q1), domestic-transfer relief (Q5) and
older-customer relief (Q6) straight from the raw complaints.csv with Python's csv module
(no pandas, no summary.json), so the build's numbers are checked against the raw file.

    python3 analysis/06_test_raw_recount.py ../data/complaints.csv
"""
import csv
import sys

PAYMENTS = "Money transfer, virtual currency, or money service"
RELIEF = {"Closed with monetary relief", "Closed with non-monetary relief", "Closed with relief"}
CLOSED = RELIEF | {"Closed with explanation", "Closed without relief", "Closed"}

tc = te = 0            # Q1: timely & closed; timely & explanation only
dc = dr = 0            # Q5: domestic transfers closed; with relief
oc = orl = 0           # Q6: tag exactly "Older American" closed; with relief
email = 0              # Q2: payment complaints submitted by Email

with open(sys.argv[1], newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        if row["Product"] != PAYMENTS:
            continue
        resp = row["Company response to consumer"]
        if row["Submitted via"] == "Email":
            email += 1
        if resp not in CLOSED:
            continue
        if row["Timely response?"] == "Yes":
            tc += 1
            te += resp == "Closed with explanation"
        if row["Sub-product"] == "Domestic (US) money transfer":
            dc += 1
            dr += resp in RELIEF
        if row["Tags"] == "Older American":
            oc += 1
            orl += resp in RELIEF

print(f"Q1 hidden figure: {te:,} of {tc:,} timely & closed = {te / tc * 100:.1f}% explanation only")
print(f"Q2 Email complaints: {email} (fewer than 3 -> must be withheld)")
print(f"Q5 domestic transfers: {dr:,} relief of {dc:,} closed = {dr / dc * 100:.2f}%")
print(f"Q6 Older American: {orl:,} relief of {oc:,} closed = {orl / oc * 100:.2f}%")
