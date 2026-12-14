# The people: stakeholders, accessibility, the missing voice

Draft for the analysis report (section: the people). The firm is a typical, unnamed mid-sized US payments app.
Quotes are located in [`RECORD.md`](RECORD.md) by Complaint ID or by paragraph of the Block consent order.
Every number is from the 2 Dec 2026 CFPB snapshot, payments filter ([`INSIGHT_REGISTER.md`](INSIGHT_REGISTER.md)).

**Labels:** *observed* = words or counts as published; *inferred* = a need I read from them; *assumption* = mine, not data.

## External stakeholder: the customer whose payment went wrong

**Who:** a customer of the app whose complaint was answered on time and closed with an explanation only: the
175,840 people behind the hidden figure (89.8% of timely, closed payment complaints). They are the least powerful
people the decision affects: they cannot see how their case was judged.

**In their own words (observed):**

| # | Complaint ID | Their words |
|---|---|---|
| R1 | 4353633 | "they reply back by saying that the issue has been resolved but it was never resolved" |
| R2 | 5290733 | "[The firm] closed the case 2 hrs after I filed the complaint, It is obvious that on they just automatically are closing cases with out investigating anything" |
| R3 | 3220740 | "Eventually they said they "escalated the complaint" but I never heard back and nothing was fixed" |
| R4 | 2782700 | "Keep on receiving the same automated responses and instructions, despite me continually telling them that they don't apply in my case" |
| R5 | 4865418 | "I have contacted "support" dozens of times and only get canned automated responses and never can speak to a human" |
| R6 | 7230615 | "recieved a boilerplate response from Account Services that my account had been deactivated" |
| R7 | 7568041 | "[The firm] kept telling me someone will call me to update me with status. NO ONE calls you back" … "This process is broken" |

**The need that matters (inferred from these words):** the problem fixed, or a real review by a person who can say
no with reasons, not only a fast reply. "Closed" is the firm's word; "resolved" is the customer's.

**How this need shaped the build** ([`app.html`](../app.html), "Your complaint was closed, but not fixed? Tell us"):

| Their words | What the build does |
|---|---|
| R1: told "resolved" when it was not | The new measure counts the **customer's** verdict (the share of closed complaints **not** flagged "not fixed"), not the firm's own closing code. |
| R3, R6: "escalated", then silence or a template | The flag gives a **reference number** and a **status the customer can see** ("Open: escalated to Tier 2 support", then "Reviewed by Tier 2"). Escalation has a named owner, not a queue. |
| R4, R5, R6: the same automated replies, a boilerplate answer, no human to reach | A **person** at Tier 2 must review every flag; no template can close it. The reference can be quoted by phone. |
| R7: "someone will call me", and no one did | The customer sees the status **themselves** on the page; it changes when Tier 2 reviews the flag, with no callback to wait for. |
| R2: closed in 2 hours | The audit samples explanation-only closes, so a fast close without an investigation is found, not rewarded. |

## Internal stakeholder: front-line complaints agents

**Who:** the agents who answer and close complaints. They do not speak anywhere in my record or the data, so their
need is **inferred**. That they are measured on answering on time is **my assumption** for a typical firm.

**The evidence that bears on them (observed, Block consent order, the published case):**

- ¶18, p.16: responses were "often a form response that did not directly respond to the consumers' individual issues".
- ¶22, p.17: "Even for consumers who were able to reach Respondent to provide Notices of Error, Respondent delayed or avoided investigations".

These lines describe what agents did, not why. Read with the data (98.3% timely; the median firm 99.74% timely),
they fit a workplace where the measured task is the reply.

**The need that matters (inferred):** a target they can meet by fixing problems, with the time and authority to do
so, and not to be blamed for a correct explanation where a complaint had no merit.

**How this need shaped the build:**

- The decision view shows **today's measure (answered on time) beside the outcome it misses (relief)**, so the
  change is argued from a baseline, and agents are not judged on a new number that appears from nowhere.
- The monthly Tier 2 audit samples **both** explanation-only and relief closes. A correct "no" is recorded as correct,
  so agents are not pushed to pay relief where none was owed (the gaming risk of the new measure).
- "What this data cannot tell you" on the page states that staff do not appear in the data, so the CPO and board do
  not read the 89.8% as proof of agents' failure.

## Accessibility: age

**Observed:** 10,130 payment complaints carry the "Older American" tag; 9,963 of them are closed. Their relief rate is
**15.45%**, against **9.63%** where no tag is reported. Phone complaints get relief more often than web complaints
(12.83% vs 9.97%), yet 94.1% of complaints come by web.

**Inferred:** some older customers may find a web form harder, or prefer to talk to a person. The data does not show this.

**How it changed the build:** the voice route uses plain language and large text, and the customer gets a reference
number they can **quote by phone**, so the route does not depend on the web form alone. The new measure is to be
reported **by channel and by tag**, so a gain for web users cannot hide a loss for phone or older customers.

It also changed a decision: the AI's suggestion of a separate older-customer desk was **rejected** (claim C3), because
older customers already get relief more often. They stay a reported segment, not the target of the change.

## The missing voice: the agents themselves

No agent, team lead or complaints manager speaks in this record. The CFPB data has no staff field, and the Block order
describes the firm's conduct, not its staff's experience.

**What their absence hides:** *why* 89.8% of timely complaints close with an explanation only. It could be targets,
scripts, workload, a lack of authority to give relief, or simply that many complaints had no merit. That last reason
is the finding that would reverse my recommendation, and only the people who close the cases can tell me which it is.
Before acting, the firm would need to ask its own agents, which is why the first audit is run by people (Tier 2), not
read from a dashboard.
