# The case: seat, firm, decision

Seat and firm locked 2 December 2026; decision locked 3 December 2026. Both hunch files were committed before this.

| | |
|---|---|
| **Seat** | Chief Product Officer |
| **Firm** | A typical, unnamed US money-transfer firm (payments). It is not a real company; no claims are made about any named firm's internal workings. |
| **Evidence about the firm's industry** | CFPB Consumer Complaint Database, payments complaints (see [`data/README.md`](data/README.md)). The CFPB is the regulator that collects and publishes complaints; it is the data source, not the firm. |
| **People decision** | Replace the complaints team's "timely response" target with a resolution target. Type: change a target or metric. Proposed by the Chief Product Officer; the board approves or refuses. |
| **Why (evidence so far)** | In payments complaints, 98.3% got a timely response (197,374 of 200,783), yet 89.85% of closed complaints were closed with an explanation only and 10.15% got any relief. Source: `analysis/outputs/product_timely.csv` and `product_outcomes.csv`; filter: Product = "Money transfer, virtual currency, or money service". Fast is not the same as fixed. |
| **Who it affects** | Customers whose payment went wrong (the least powerful); front-line complaints agents, whose work is measured by the target. |
