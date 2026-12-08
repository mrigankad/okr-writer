# OKR patterns

## Objectives: qualitative, inspiring, no numbers

An objective says where the team is going and why it matters. A reader should be able to picture the change without a spreadsheet.

| Weak (task or number) | Better (qualitative) |
|---|---|
| Launch the self-serve portal | Customers solve their own billing questions without waiting |
| Increase NPS by 15 points | Clients recommend us to peers without being asked |
| Hire 4 engineers | The platform team ships without waiting on the same two people |
| Complete the ISO audit | Auditors find our controls working as written |

Rules of thumb:
- One to three objectives per team per period. More than three means no priority.
- No digits in the objective text. Numbers belong in the key results.
- Start with the change, not the work item. "Customers ..." or "The team ..." reads better than a verb like "Launch" or "Build".

## Key results: measurable outcomes

A key result is a measure that moves when the objective is achieved. It has a baseline (where we are now), a target (where we need to be), and an owner (the person accountable for the number).

Format used by the checker:

```
- KR1.2: <measure> rises from <baseline> to <target> by <date>. Baseline: <value>. Target: <value>. Owner: <role>.
```

Outcome versus task:

| Task (rejected) | Outcome (accepted) |
|---|---|
| Launch the referral programme | Referred customers make up 20% of new sign-ups (baseline 4%) |
| Complete the CRM migration | 100% of open deals are in the new CRM and sales pipeline reports match finance (baseline 62%) |
| Build an onboarding video series | New users reach first success in under 10 minutes (baseline 26 minutes) |
| Write help articles | Support tickets about setup fall from 340 to 200 a month |

A quick test: if the KR would still be true after the work is done but the result did not change, it is a task. Delete it or rewrite it around the result.

## Counts

- Key results per objective: 2 to 4. One KR is a task list in disguise. Five or more splits focus.
- Objectives per team: 1 to 3.

## Confidence and cadence

Confidence is the owner's honest estimate, on a 1 to 10 scale, that the KR or objective lands by the end of the period. See `references/checkin-and-confidence.md` for the scale and how to score it at check-in.

Check-in cadence is written next to the objective, for example `Check-in: weekly, 15 minutes, objective owner leads`.

## Worked example: rewriting a weak set

Input from a manager: "Q3: launch onboarding improvements, make customers happier, hire two people, ship the new dashboard."

Step 1. Pull out the outcomes. Launching is a task. "Happier" has no measure. Hiring is an input. The dashboard is a task.

Step 2. Write two objectives that describe change.
- Objective 1: New accounts reach their first useful result without help from support.
- Objective 2: Managers see problems in their team's work before the weekly meeting.

Step 3. Give each objective two to four KRs with baselines.
- KR1.1: Accounts that complete setup within 24 hours rise from 48% to 70% of new sign-ups. Baseline: 48%. Target: 70%. Owner: Head of Onboarding.
- KR1.2: Setup tickets per 100 new accounts fall from 31 to 18. Baseline: 31. Target: 18. Owner: Support Lead.
- KR2.1: Managers open the team health view at least once a week, from 2 of 9 managers to 8 of 9. Baseline: 2. Target: 8. Owner: Product Lead.

Step 4. Set confidence and cadence, then run the checker. Hiring and the dashboard launch move to a project plan, not the OKR set.

## Common failure modes

- Objectives that are KRs in disguise: "Reduce churn to 3%". Move the number to a KR.
- KRs with no baseline: the team cannot tell progress from noise. Pull the baseline from the last two periods, or write "new metric, baseline set in week 2" and treat that as a WARN to fix.
- Owners who are committees: name one role.
- Vanity measures: page views, emails sent, training sessions held. Pair them with the outcome they are meant to drive.
