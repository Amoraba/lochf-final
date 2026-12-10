# The case: seat, firm, decision

Seat and firm locked 2 December 2026; decision locked 3 December 2026. Both hunch files were committed before this.

| | |
|---|---|
| **Seat** | Chief Product Officer |
| **Firm** | A mid-sized US payments app: **typical and unnamed**, not a real company. No claims are made about any named firm's internal workings. Every figure in this project is CFPB complaints across many firms, not this firm's own record. Block, Inc. appears only as the published case, not as the firm. |
| **Evidence about the firm's industry** | CFPB Consumer Complaint Database, payments complaints (see [`data/README.md`](data/README.md)). The CFPB is the regulator that collects and publishes complaints; it is the data source, not the firm. |
| **People decision** | Replace the complaints team's "timely response" target with a resolution target. Type: change a target or metric. Proposed by the Chief Product Officer; the board approves or refuses. |
| **Why the CPO, and who implements** | Complaint handling is part of the product: the in-app help, the case status a customer sees and the metric on the complaints dashboard are product decisions the CPO owns. Agents' day-to-day targets sit with the **Head of Customer Operations**, who implements the change and runs the audit. The CPO sponsors it and takes it to the board; the board memo is written for the board, with the Head of Customer Operations named as the owner of delivery. |
| **The new measure** | Share of closed complaints the customer does **not** flag "not fixed" (the voice route on the decision page). Customer satisfaction is **not** used: the CFPB data has no satisfaction field, so it is dropped from the decision. |
| **Stopping the new metric being gamed** | A monthly audit by Tier 2 samples **both** explanation-only closes (was relief owed?) and relief closes (was relief paid where none was owed?), and tracks hard case types (fraud, funds held) so they are not avoided. |
| **Limits** | Relief is the firm's own coding, not proof a problem was fixed. Explanation-only is not failure in itself: some complaints have no merit. |
| **What would reverse the recommendation** | If the audit shows most explanation-only closes were correct (the complaint had no merit), the 89.8% is not hidden failure, and the timely target stays. |
| **Who the hidden figure is hidden from** | In the typical firm, the board and CPO see only "98.3% on time" on the complaints dashboard; customers see only that they got a reply. `app.html` shows the 89.8% to the CPO and board; `index.html` shows it to customers. |
| **Accessibility (age)** | 9,963 closed payment complaints carry the "Older American" tag (observed). That some older customers find web forms harder or prefer the phone is **inferred**. It shaped the voice route: plain language, large text, and a reference number they can quote by phone. |
| **Assumption** | That agents in a typical firm are measured on answering on time is **my assumption**, not data. The Block consent order supports the pattern: responses were "often a form response that did not directly respond to the consumers' individual issues" (¶18, p.16), and Block "delayed or avoided investigations" (¶22, p.17). |
| **Why (evidence so far)** | In payments complaints, 98.3% got a timely response (197,374 of 200,783), yet 89.85% of closed complaints were closed with an explanation only and 10.15% got any relief. Source: `analysis/outputs/product_timely.csv` and `product_outcomes.csv`; filter: Product = "Money transfer, virtual currency, or money service". Fast is not the same as fixed. |
| **Who it affects** | Customers whose payment went wrong (the least powerful); front-line complaints agents, whose work is measured by the target. |
