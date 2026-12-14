# Decision record

Each decision links to the evidence that dates it: a commit, an [`ai-log/`](../ai-log/) step or a test.

| # | Decision | Options | My criteria | What decided it | What would have changed my mind |
|---|---|---|---|---|---|
| 1 | **Topic:** replace the "timely response" target with a resolution target (`405a338`, ai-log 11) | Four the AI offered (3 Dec): this; a second review before explanation-only closes; an older-customer phone route; rewarding agents for complaints not returning | A board can approve or refuse it; the data can change it; people are in it | 98.3% timely while 89.85% of closed complaints got an explanation only: a target that is met but tells the board little. The AI recommended it too; the second review survives in the Tier 2 route | If firms that are timely also gave more relief (F4: rank correlation only 0.25 across 75 firms), the target would not be the problem |
| 2 | **Dataset:** CFPB complaints, full file, in Python (`dee6908`, ai-log 1–10) | Synthetic data for a fictitious EU firm (the AI's first suggestion); a sample; the full CFPB file | Real people's outcomes; 50,000+ rows; open licence; a way to get customers' own words | Real outcomes for 200,783 payment complaints, CC0, plus consented narratives. Excel cut the file at 1,048,576 rows (`dead-ends/`), so Python | If no copy of the narratives had existed, I would have had no customer voice and would have weighed synthetic data again |
| 3 | **Design: who sees a "not fixed" flag** (`ab20095`, test Q3) | The board; a complaints team lead; a named Tier 2 person, with leaders seeing counts only | The customer gets a real review; no customer can be singled out; leaders see patterns | Test Q3 failed: I expected Tier 2; the page sent it to a team lead, so I changed the page | If Tier 2 could not review every flag in time, a lead with authority to compensate would be the fallback |
| 4 | **Theory:** Taylor against Greenleaf, with Campbell's law (`c1cff71`) | Transformational leadership (Bass); servant leadership (Greenleaf); scientific management (Taylor) | Which theory the data can actually show, not which I prefer | The data records standard tasks, one timed output and form replies: Taylor explains it. Servant leadership guides the decision but leaves no trace in the data | If the data held any staff measure (authority, workload), I could test the contemporary theory directly |
| 5 | **Stakeholder request changed:** "I want a refund of all the fraudulent charges [the firm] facilitated" (Complaint 5290733) | Automatic refund on every flag; ignore it; a named review that must compensate where the firm erred | Serve the need (an investigation) without making relief the next gamed number | Campbell's law: any single number becomes a target. Automatic refunds would pay where none was owed | If the audit found flagged cases were almost always owed relief, an automatic refund below a set amount would be fairer |
| 6 | **AI suggestion rejected:** a dedicated older-customer desk (claim C3, ai-log 16) | Build the desk; drop older customers; keep them as a reported segment | Does the full file show they are underserved? | Older Americans get relief **more** often: 15.45% (9,963 closed) against 9.63% untagged | If older customers' relief had been lower than average, the desk would have been a fair decision |
| 7 | **Seat:** stay as Chief Product Officer after the lecturer's note (`9d51be5`, ai-log 23) | Switch to Head of Customer Operations; stay CPO | Who owns what the customer sees | The flag, status and dashboard are product; agents' targets are not, so the Head of Customer Operations owns delivery | If the flag and audit had no product part, the seat should move |
| 8 | **Measure: drop customer satisfaction** (ai-log 12, 23) | Satisfaction as the new measure (my first idea); satisfaction alongside; drop it | The data must be able to show it, or I must say where it comes from | The CFPB file has no satisfaction field ("Consumer disputed?" ended in 2017) | A firm survey linked to complaint IDs would let it come back |

## How I decide

<!-- TO WRITE IN YOUR OWN WORDS (2–3 sentences): how you usually decide — instinct, data, AI, other people —
and what this project showed. Example of what to cover, not text to copy: where you started (instinct or a hunch),
what you checked it against, and when other people (the lecturer) or the AI changed a decision. -->

**[Your words here]**

## A bias I caught in myself

<!-- TO WRITE IN YOUR OWN WORDS: name the bias, the moment (date + evidence), and what you did about it.
Candidates from the record — pick only one that is honestly true for you:
  - Overconfidence / confirmation: trusting the Block 0.34% until the lecturer could not reproduce it (10 Dec; K4, ai-log 22).
  - Anchoring: writing the decision hunch after the AI had shown headline payment numbers (2 Dec; ai-log 3).
  - Automation bias: accepting an AI number before checking it (e.g. the "about 196,000" closed estimate, ai-log 13). -->

**[Your words here]**
