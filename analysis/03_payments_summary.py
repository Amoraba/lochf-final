"""
03_payments_summary.py
Preparation step + stored summary for the decision view.

Reads the FULL complaints.csv (every row, in chunks), applies the one deliberate
filter (payments product label), records counts before and after each step, and
writes the summary the pages read. The pages never read raw rows.

    python3 analysis/03_payments_summary.py ../data/complaints.csv

Outputs:
    analysis/outputs/payments_prep_steps.csv   counts before/after each step
    summary.json                                the stored summary (repo root, read by app.html)

Privacy: any figure about fewer than MIN_PEOPLE complaints is withheld (null + "suppressed").
"""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "data/complaints.csv")
REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "analysis" / "outputs"
OUT.mkdir(exist_ok=True)

PAYMENTS = "Money transfer, virtual currency, or money service"   # current label, Apr 2017 onward
OLD_PAYMENT_LABELS = ["Money transfers", "Virtual currency"]       # retired labels, counted but not used
MIN_PEOPLE = 3

# Outcome codes: same definitions as 01_products_issues.py and DATA_DICTIONARY.md
RELIEF = {"Closed with monetary relief", "Closed with non-monetary relief", "Closed with relief"}
NO_RELIEF = {"Closed with explanation", "Closed without relief", "Closed"}
CLOSED = RELIEF | NO_RELIEF

COLS = ["Date received", "Product", "Sub-product", "Issue", "Company", "State", "Tags",
        "Submitted via", "Company response to consumer", "Timely response?",
        "Company public response", "Complaint ID"]

total = 0
old_label_rows = Counter()
pay_frames = []

for chunk in pd.read_csv(SRC, usecols=COLS, dtype=str, chunksize=1_000_000, keep_default_na=False):
    total += len(chunk)
    old_label_rows.update(chunk.loc[chunk["Product"].isin(OLD_PAYMENT_LABELS), "Product"].value_counts().to_dict())
    pay_frames.append(chunk[chunk["Product"] == PAYMENTS])
    print(f"read {total:,}", flush=True)

pay = pd.concat(pay_frames, ignore_index=True)
resp = pay["Company response to consumer"]
pay["closed"] = resp.isin(CLOSED)
pay["relief"] = resp.isin(RELIEF)
pay["explanation_only"] = resp.eq("Closed with explanation")
pay["timely"] = pay["Timely response?"].eq("Yes")
pay["year"] = pay["Date received"].str[:4]

# ---- preparation steps, counts before and after ----
closed = pay[pay["closed"]]
steps = [
    {"step": 0, "action": "Full file, no filter", "rows_before": total, "rows_after": total,
     "removed": 0, "why": "Every row read in 1M-row chunks."},
    {"step": 1, "action": f'Keep Product == "{PAYMENTS}"', "rows_before": total, "rows_after": len(pay),
     "removed": total - len(pay),
     "why": "The seat is a payments firm. Retired labels kept out (see note): "
            + ", ".join(f"{k} {v:,}" for k, v in old_label_rows.items())},
    {"step": 2, "action": "For outcome rates only: keep closed complaints (relief + no-relief codes)",
     "rows_before": len(pay), "rows_after": len(closed), "removed": len(pay) - len(closed),
     "why": '"In progress", "Untimely response" and blank are not outcomes.'},
]
pd.DataFrame(steps).to_csv(OUT / "payments_prep_steps.csv", index=False)


def pct(a, b):
    return round(a / b * 100, 2) if b else None


def rates(df):
    """Volume, timely %, and outcome rates for a group, with privacy suppression."""
    n, c = len(df), int(df["closed"].sum())
    if n < MIN_PEOPLE:
        return {"complaints": None, "suppressed": True}
    out = {"complaints": n, "timely_pct": pct(df["timely"].sum(), n), "closed": c}
    if c >= MIN_PEOPLE:
        out["relief_pct"] = pct(df["relief"].sum(), c)
        out["explanation_only_pct"] = pct(df["explanation_only"].sum(), c)
    else:
        out["relief_pct"] = out["explanation_only_pct"] = None
        out["outcome_suppressed"] = True
    return out


def breakdown(col, top=None):
    groups = {k: rates(g) for k, g in pay.groupby(col)}
    items = sorted(groups.items(), key=lambda kv: -(kv[1]["complaints"] or 0))
    return dict(items[:top] if top else items)


timely_closed = closed[closed["timely"]]
company_counts = pay["Company"].value_counts()

summary = {
    "meta": {
        "title": "Payments complaints summary for the decision view",
        "firm": "Typical, unnamed US money-transfer firm (industry-wide CFPB evidence; not a real firm's data)",
        "source": "CFPB Consumer Complaint Database, complaints.csv, snapshot 2 Dec 2026",
        "source_sha256": "c8fc9bdd92fd4863083328b43801370e45904b095cd8b7f25ec4ccb8773be0c7",
        "file": "complaints.csv",
        "filter": f'Product == "{PAYMENTS}"',
        "rows_in_file": total,
        "rows_after_filter": len(pay),
        "period": [pay["Date received"].min(), pay["Date received"].max()],
        "relief_codes": sorted(RELIEF),
        "no_relief_codes": sorted(NO_RELIEF),
        "privacy_rule": f"Figures about fewer than {MIN_PEOPLE} complaints are withheld.",
        "script": "analysis/03_payments_summary.py",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M"),
    },
    "headline": {
        "complaints": len(pay),
        "timely_yes": int(pay["timely"].sum()),
        "timely_pct": pct(pay["timely"].sum(), len(pay)),
        "closed": len(closed),
        "relief": int(closed["relief"].sum()),
        "relief_pct_of_closed": pct(closed["relief"].sum(), len(closed)),
        "explanation_only": int(closed["explanation_only"].sum()),
        "explanation_only_pct_of_closed": pct(closed["explanation_only"].sum(), len(closed)),
        "outcomes": resp.value_counts().to_dict(),
    },
    "hidden_figure": {
        "label": "Timely, but not fixed",
        "timely_and_closed": len(timely_closed),
        "timely_and_explanation_only": int(timely_closed["explanation_only"].sum()),
        "pct_of_timely_closed_that_were_explanation_only":
            pct(timely_closed["explanation_only"].sum(), len(timely_closed)),
        "filter": f'Product == "{PAYMENTS}" AND Timely response? == "Yes" AND response is a closed code',
    },
    "by_year": breakdown("year"),
    "by_issue": breakdown("Issue"),
    "by_sub_product": breakdown("Sub-product"),
    "by_channel": breakdown("Submitted via"),
    "by_tag": breakdown(pay["Tags"].replace("", "(not reported)")),
    "by_state": breakdown("State"),
    "companies": {
        "distinct": int(company_counts.size),
        "top5_share_pct": pct(company_counts.head(5).sum(), len(pay)),
        "note": "Industry concentration only; the firm in this case is typical and unnamed.",
    },
    "public_response": pay["Company public response"].replace("", "(blank)").value_counts().to_dict(),
}

(REPO / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
print(json.dumps({k: summary[k] for k in ["headline", "hidden_figure"]}, indent=1))
print(pd.DataFrame(steps)[["step", "rows_before", "rows_after", "removed"]].to_string(index=False))
sha = hashlib.sha256((REPO / "summary.json").read_bytes()).hexdigest()
print("summary.json sha256", sha)
