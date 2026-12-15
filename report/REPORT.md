# Analysis report

**Seat:** Chief Product Officer · **Firm:** a mid-sized US payments app, **typical and unnamed** (not a real firm).
Every figure is CFPB complaints across many US firms (snapshot 2 Dec 2026, full file of 19,579,889 rows, payments
filter `Product == "Money transfer, virtual currency, or money service"`, 200,783 rows), not this firm's own record.
Each number is traced to its file and filter in [`INSIGHT_REGISTER.md`](../analysis/INSIGHT_REGISTER.md).

## 1. Hunch and question

My decision hunch, committed on 2 Dec 2026 (`a760aca`) and left unedited:

> "there might be a product that has more complaints comparing to other products, we need to examine this, also there might be a common complaint that shows across products that we also need to examine, overall we want to see the relationship between complaints and products and understand if there's anything wrong with the process setup here to advise the company"

**Disclosure:** I wrote it after the AI had shown me headline payment counts from the CFPB API that afternoon
(200,783 payment complaints; 88.9% "Closed with explanation"). This is recorded in [`ai-log`](../ai-log/2026-12-02_session-01.md), step 3.

**Question:** *Should the complaints team of a mid-sized US payments app be measured on fixing problems, not on answering fast?*

**Decision:** replace the "timely response" target with a resolution target. The CPO proposes; the board approves or
refuses; the Head of Customer Operations implements.

## 2. Diagnosis: what the data shows

| # | Finding | Number |
|---|---|---|
| F1 | **Hidden figure:** answered on time, closed with an explanation only | **175,840 of 195,811 = 89.8%** (89.9% with a 60-day cutoff; recounted by a second script) |
| — | Answered on time (the current target) | 197,374 of 200,783 = 98.3% |
| F4 | Firms with 100+ complaints that are ≥99% timely | 44 of 75; their relief ranges **0% to 33.2%**; rank correlation of timely and relief across all 75 = 0.25 |
| F3 | One firm (Block, Inc.) | 29.3% of payment complaints, 0.05% relief; relief without it **14.38%** |
| F2 | January 2025 | 49,743 complaints in a month (about 1,400 a month in 2024); 12,644 about Block on 17 Jan 2025, the day after the CFPB order |
| F5 | Domestic (US) money transfer | 99.33% timely, **5.37%** relief (87,291 complaints) |
| F6 | Older American tag / phone channel | relief 15.45% / 12.83%, against 9.63% untagged / 9.97% web |

The current target is met almost everywhere and tells the board almost nothing. Nearly every firm is timely, yet
relief varies from none to a third of cases, so timeliness cannot tell a firm that fixes problems from one that does
not (F4). The industry average also misleads: one firm's surge pulls relief down to 10.15%, when the other firms together give relief in
14.38% of cases (F3). Only the full file shows this; a yearly total or a sample would have hidden the January 2025 surge (F2).

My hunch asked whether one product carries the problem. Within payments, it is sharpest in domestic transfers (F5),
which is where the pilot should start. But the main pattern is not one product: it is a process that is measured on the
reply, across firms and sub-products. One customer put it in five words:

> "This process is broken" (Complaint 7568041)

**What the data cannot show.** Relief is the firm's own coding, not proof of a fix; and an explanation is not failure
in itself, because some complaints have no merit. The data has no satisfaction field, no resolution date, no reason for
filing and no staff. It describes complaints sent to the regulator, a fraction of any firm's own complaints. So the
89.8% shows that the target is blind, not that 89.8% of customers were wronged. The board needs the firm's own figures
and an audit of explanation-only closes before it can know how much of the 89.8% is failure, which is why both are
the first actions in the memo.

## 3. The theory lens

**Classical against contemporary.** Scientific management (Taylor, 1911) splits work into a standard task measured on
one timed output. The complaints process fits it closely: one measured output, met in 98.3% of cases (median firm
99.74%); a standard result, 89.8% explanation-only; and replies the regulator called "often a form response that did
not directly respond to the consumers' individual issues" (Block order ¶18, p.16). Customers say the same:

> "Keep on receiving the same automated responses and instructions, despite me continually telling them that they don't apply in my case" (Complaint 2782700)

Servant leadership (Greenleaf, 1977) puts serving front-line staff and customers first, and predicts that agents with
time and authority would fix more and that customers would be heard. **Taylor explains the setting better**: everything
the data records is what a timed, single-output target produces, while servant leadership leaves no trace in the data.
It is the better guide to the decision, not the better explanation of what happened.

**Culture: Schein's levels (Schein, 1985).** *Artefacts:* the "98.3% on time" figure and the form reply. *Espoused
values:* firms' public responses. Of 198,609 closed payment complaints, 96 say the complaint "represents an opportunity
for improvement", 2,032 that the company "acted appropriately", and 170,145 (86%) say nothing. *Basic assumption
(inferred):* **a complaint answered is a complaint handled.** It is never stated, but it is what makes the 89.8% invisible.

**Human factors: metric gaming (Campbell, 1979).** The more one measure drives decisions, the more it distorts the work
it measures. Block was 99% timely overall, yet gave relief in 24 of 6,980 closed money-transfer complaints received
before 16 Jan 2025 (0.34%), against 11,480 of 78,493 (14.63%) at other firms. The measured target was met in full while
the unmeasured outcome nearly vanished. A customer saw it from outside:

> "[The firm] closed the case 2 hrs after I filed the complaint" (Complaint 5290733)

## 4. The people

**External: the customer whose payment went wrong.** Their words:

> "they reply back by saying that the issue has been resolved but it was never resolved" (Complaint 4353633)

> "Eventually they said they "escalated the complaint" but I never heard back and nothing was fixed" (Complaint 3220740)

> "I have contacted "support" dozens of times and only get canned automated responses and never can speak to a human" (Complaint 4865418)

> "[The firm] kept telling me someone will call me to update me with status. NO ONE calls you back" (Complaint 7568041)

The need (inferred from these words) is a fix, or a real review by a person, not only a fast reply. It shaped the voice
route: the new measure counts the customer's verdict ("not fixed"), not the firm's closing code; a flag gives a reference
number and a status the customer sees themselves, with no callback to wait for; and a named Tier 2 person, not a template, must
review every flag.

**Internal: front-line agents.** They do not speak in the record, so their need is **inferred**, and that they are
measured on timeliness is **my assumption** for a typical firm. The evidence that bears on them is the Block order: "Even
for consumers who were able to reach Respondent to provide Notices of Error, Respondent delayed or avoided investigations"
(¶22, p.17). Their need is a target they can meet by fixing problems, without being blamed for a correct "no". It shaped
the audit, which samples **both** explanation-only and relief closes, so a correct explanation counts as correct.

**Accessibility: age.** 9,963 closed payment complaints carry the "Older American" tag; their relief rate is higher
(15.45%), and phone complaints get relief more often than web (12.83% vs 9.97%). That some older customers find web forms
harder is inferred. The voice route therefore uses plain language and large text, and the reference can be quoted by phone.
The AI's suggestion of a separate older-customer desk was rejected by this count (claim C3).

**The missing voice: the agents themselves.** Their absence hides *why* explanation-only closes happen: targets, scripts,
workload, no authority to give relief, or complaints without merit. That last reason would reverse my recommendation, and
only the people who close cases can tell me. Full section: [`PEOPLE.md`](../analysis/PEOPLE.md).

## 5. The published case

**Case:** the CFPB's enforcement against Block, Inc. (Cash App), January 2025: a culture and leadership failure in
complaint and dispute handling. **Central claim:** Block's handling of customers' disputes failed them. **Primary
source:** CFPB Consent Order, File No. 2025-CFPB-0001, filed 16 Jan 2025. **The line that supports it:**

> "Even for consumers who were able to reach Respondent to provide Notices of Error, Respondent delayed or avoided investigations" (¶22, p.17)

The order sets redress of up to $120 million (¶117, p.56) and a civil money penalty of $55 million (¶126, p.61).
A Block customer's complaint from 2023, answered on time and closed with an explanation only, shows the same
pattern from outside, after an escalation:

> "recieved a boilerplate response from Account Services that my account had been deactivated" (Complaint 7230615)

**What it implies for my decision:** a firm can meet a timeliness target in full and still be found to avoid
investigating. Keeping "timely response" as the main target keeps that risk out of the board's sight; a resolution
target, checked by an audit, measures what the regulator judged.

## 6. Competitive advantage

Under the resource-based view, an advantage must be valuable, rare and hard to imitate (Barney, 1991). **Timeliness is
not rare:** 44 of 75 firms are 99%+ timely, so it gives parity at best. **Fixing problems is rare:** among those 44,
relief runs from 0% to 33.2%. A culture that fixes problems is hard to copy because it is built over time (Barney, 1986),
and its absence is costly, as Block's $55 million penalty shows. In payments, the advantage
lies in the fix, not the speed. A leadership that measures only replies gives that advantage away.

**A design choice the theory shaped.** Campbell's law predicts that the new measure will be gamed too, by paying relief
where none was owed or avoiding hard cases. So the build does not swap one number for another: the decision view shows
today's measure beside the outcome it misses, and the decision includes a monthly audit of both kinds of close.

**One limit of these theories.** Schein's levels assume one shared culture. Martin (1992) argues culture can be
fragmented, with agents, managers and the board holding different assumptions. My data is industry-wide and has no
staff in it, so I can see artefacts and espoused values but only infer the basic assumption, and cannot test whether it
is shared.

## References

- Barney, J.B. (1986) 'Organizational culture: can it be a source of sustained competitive advantage?', *Academy of Management Review*, 11(3), pp. 656–665.
- Barney, J. (1991) 'Firm resources and sustained competitive advantage', *Journal of Management*, 17(1), pp. 99–120.
- Campbell, D.T. (1979) 'Assessing the impact of planned social change', *Evaluation and Program Planning*, 2(1), pp. 67–90.
- Consumer Financial Protection Bureau (2025) *Consent Order, In the Matter of Block, Inc.*, File No. 2025-CFPB-0001, 16 January.
- Consumer Financial Protection Bureau (2026) *Consumer Complaint Database*, snapshot downloaded 2 December 2026.
- Greenleaf, R.K. (1977) *Servant Leadership: A Journey into the Nature of Legitimate Power and Greatness*. New York: Paulist Press.
- Martin, J. (1992) *Cultures in Organizations: Three Perspectives*. New York: Oxford University Press.
- Schein, E.H. (1985) *Organizational Culture and Leadership*. San Francisco: Jossey-Bass.
- Taylor, F.W. (1911) *The Principles of Scientific Management*. New York: Harper & Brothers.
