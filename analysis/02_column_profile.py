"""
02_column_profile.py
Profiles every column of a complaints CSV over the full file (no rows cut):
blank count and share, distinct values, min/max for dates, top values.
Feeds data/DATA_DICTIONARY.md.

    python3 analysis/02_column_profile.py ../data/complaints.csv main
    python3 analysis/02_column_profile.py ../data/kaggle_complaints_narratives.csv kaggle
"""
import sys
from collections import Counter
from pathlib import Path

import pandas as pd

SRC, LABEL = Path(sys.argv[1]), sys.argv[2]
OUT = Path(__file__).parent / "outputs"
OUT.mkdir(exist_ok=True)

TEXT_COLS = {"Consumer complaint narrative", "Complaint ID", "ZIP code"}  # too many distinct values to tally
BLANKS = {"", "None", "N/A"}

total = 0
blank = Counter()
tallies = {}
distinct_sets = {}
lengths = Counter()

for chunk in pd.read_csv(SRC, dtype=str, chunksize=1_000_000, keep_default_na=False):
    total += len(chunk)
    for col in chunk.columns:
        s = chunk[col]
        blank[col] += int(s.isin(BLANKS).sum())
        if col in TEXT_COLS:
            if col == "Consumer complaint narrative":
                lengths[col] += int(s.str.len().sum())
            else:
                distinct_sets.setdefault(col, set()).update(s.unique())
        else:
            tallies.setdefault(col, Counter()).update(s.value_counts().to_dict())
    print(f"{LABEL}: read {total:,}", flush=True)

rows = []
for col in blank:
    t = tallies.get(col)
    n_distinct = len(t) if t else len(distinct_sets.get(col, ())) or None
    top = "; ".join(f"{k or '(blank)'} ({v:,})" for k, v in t.most_common(5)) if t else ""
    lo = hi = ""
    if col.startswith("Date"):
        keys = [k for k in t if k not in BLANKS]
        lo, hi = min(keys)[:10], max(keys)[:10]
    rows.append({"column": col, "rows": total, "blank": blank[col],
                 "blank_pct": round(blank[col] / total * 100, 2),
                 "distinct": n_distinct, "min": lo, "max": hi, "top_values": top})

pd.DataFrame(rows).to_csv(OUT / f"column_profile_{LABEL}.csv", index=False)
print("done", OUT / f"column_profile_{LABEL}.csv")
