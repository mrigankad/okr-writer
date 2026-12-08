---
name: okr-writer
description: |
  Turns a goal or a rough list of plans into OKRs: one to three qualitative objectives, two to four key results each, with baseline, target and owner, plus a confidence score and a check-in cadence.
  Runs a checker that lints OKR Markdown or JSON: key result count, numbers and baselines, task verbs, numbers inside objectives.
  Use when someone says "OKR", "okrs for", "objectives and key results", "key results for", "set quarterly goals", "write the goals for Q", or pastes a goal and asks for measurable outcomes.
metadata:
  version: "1.0.0"
---

# OKR writer

## Why it exists
Most OKR sets are task lists with percentages attached. "Launch the portal" with a checkbox does not tell anyone whether customers are better off. An objective that is inspiring, a key result that is a measured outcome, and a named owner turn the set into something a team can argue with at check-in.

Two things separate a usable OKR set from a planning document:
- **Outcome, not task.** A KR moves when the world changes. A task is done when the work is done, and the world may not have changed.
- **A baseline.** A target with no starting point cannot show progress. "Reach 80%" means nothing until the team knows it started at 58%.
- **A score the owner will defend.** Confidence written before the period starts is a promise to check against later. Without it, every check-in becomes a status report.

The checker exists because these three rules are easy to skip when the set is written in a hurry. It catches the missing parts; a human still decides whether the objective is worth the team's year.

## Working rules
- The output is OKRs and a short note on confidence and cadence. Do not write the plan that delivers them; the project plan is a separate document.
- One to three objectives. Two to four key results per objective. Anything outside that range is a draft to cut, not a final set.
- Objectives are words only. No digits, no percentages, no dates. The numbers go into the KRs.
- Every KR has a measure with a number, a baseline, a target and one owner (a role, not a committee).
- Use the checker's markdown or JSON format so the output can be linted again after edits. See `references/okr-template.md`.
- Confidence is on a 1 to 10 scale and comes from evidence, not hope. See `references/checkin-and-confidence.md`.
- If the source material has no baseline, say so and mark the KR as "baseline set in week 2" with a WARN in the check. Do not invent a baseline.
- Keep the period and the team in the header. An OKR set without them cannot be compared with the next one.
- Write for the person who will score the KR at check-in. If that person cannot say what "done" looks like from the text alone, rewrite the KR.
- Use the team's own words for customers, products and metrics when the user supplies them. Do not swap in generic terms such as "users" for a named segment.
- Ask for the period end date if it is missing. A KR without a date cannot be marked late.

## How to work
1. **Get the goal in one sentence.** Ask what changes for customers, the team or the business if this works. If the answer is a launch date, ask again.
2. **Write the objectives first, with no numbers.** Draft three, keep the best one or two. Read each aloud. It should describe a change a stranger could picture.
3. **Pull outcomes from the task list.** For each planned task, ask "what number moves if this task succeeds?" Write that number down. If none moves, the task is an input and belongs in the project plan.
4. **Write two to four KRs per objective.** Each has the measure, the baseline, the target, the date and an owner. Use `references/okr-patterns.md` for weak and strong examples.
5. **Set confidence and cadence.** Score each objective from the evidence available today. Pick a cadence: weekly, fortnightly or monthly.
6. **Save the set** as `okrs.md` (or `okrs.json`) in the template format.
7. **Run the checker and fix.** `python -I scripts/check_okr.py okrs.md`. Fix every FAIL first. Read each WARN and either fix it or keep it with a one-line reason. Repeat until there are no FAILs and the score is at least 90.
8. **Send the set to each KR owner** and ask them to confirm the baseline and the target in writing. A KR the owner has not seen is a draft.
9. **Return the set** with the checker output and the list of kept WARNs.

## Output spec
A markdown document with:
- **Header**: period, team, one-line context.
- **Objectives**: each as `## Objective n: text`, followed by `Confidence:` and `Check-in:` lines.
- **Key results**: under each objective as bullets `- KRn.m: ...` with the measure, baseline, target, date and owner in the text.
- **Check**: the checker score and any WARN kept, with a reason.
- **Open items**: baselines still missing and the date they will be set. Leave the section out only when there are none.

Optional: the same content as `okrs.json` (schema in `references/okr-template.md`), so dashboards can read it.

## 1. Objectives describe change, not work
Before: "Objective: Launch the new onboarding flow."
After: "Objective: New accounts reach their first useful result without help from support."
The checker flags an objective that opens with a task verb.

## 2. Keep numbers out of objectives
Before: "Objective: Grow revenue by 30 percent."
After: "Objective: Existing customers buy more of what they already use." The 30 percent moves to a KR.
An objective with a digit is a FAIL.

## 3. Two to four key results, never one
Before: one KR per objective, which is really a task list.
After: two or three KRs that measure different sides of the same change, such as adoption, quality and speed.
The checker fails any objective with fewer than two or more than four KRs.

## 4. Every KR has a number
Before: "Improve the response time for support tickets."
After: "Median first response to support tickets falls from 9 hours to 2 hours. Baseline: 9 hours. Target: 2 hours. Owner: Support Lead."
A KR with no digit in its text is a FAIL.

## 5. Baseline and target are both numbers
Before: "Target: better." or no baseline at all.
After: "Baseline: 58%. Target: 80%."
Both must contain a digit. A missing baseline is a FAIL, not a WARN, because progress cannot be measured without it.

## 6. One owner per KR
Before: "Owner: Sales and Marketing." (Two owners means none.)
After: "Owner: Head of Sales Operations."
Use a role or a name, never a committee. The owner reports the number at check-in.

## 7. Outcomes, not tasks
Before: "Complete the CRM migration."
After: "100% of open deals are in the new CRM and pipeline reports match finance, up from 62%."
A quick test: if the KR is still true after the work is done but nothing changed for users, it is a task. Rewrite it.

## 8. Task verbs are a warning, not a verdict
Words such as launch, build, complete, ship, deploy, publish, write, hire and set up are flagged. Some KRs legitimately use them ("publish 12 case studies" is an output). If a task verb stays, the KR should still name the result it drives, and the reason goes in the check notes.

## 9. Baselines come from data
Before: "Baseline: about 50%." (A guess.)
After: "Baseline: 48%, from the last 8 weeks of the onboarding dashboard."
If the data does not exist, the KR says so and the first check-in sets the baseline. Do not back-fill with a round number.

## 10. Confidence comes from evidence
Before: "Confidence: 9/10." (No reason given.)
After: "Confidence: 6/10. Setup tickets fell 10 percent last month, but the new flow is not yet in the mobile app."
Write the reason in the note next to the score, in one line.

## 11. Cadence is written, not implied
Before: no check-in line, or "check-in when needed."
After: "Check-in: fortnightly, 30 minutes, objective owner leads."
The checker warns when the cadence line is missing.

## 12. Fewer objectives, sharper focus
Before: five objectives with no ranking, each with a KR that says "maintain".
After: two objectives the team would fight for, and the other three moved to the project plan.
If the team cannot name what it will stop doing, it has too many objectives.

## 13. Numbers that are not outcomes are inputs
Before: "Run 40 training sessions." (A count of effort.)
After: pair the input with the outcome it is meant to move, or move it to the plan: "Certified agents handle 60% of escalations, from 22%."
Inputs can be tracked in the project plan. They do not count as KRs.

## 14. No padding to reach four KRs
Before: a fourth KR that restates the first one with a different number.
After: three honest KRs and a note that the objective has no fourth measure yet.
A KR that does not add information makes the set harder to check.

## 15. Plain words in the set
Write the KR so a new hire can read it cold. Name the customer or the metric, not an internal project code. Avoid jargon the team would not say in a meeting.

## 16. Check before you send
Run the checker, read the WARN lines out loud, and confirm each objective still reads as a change. Only then return the set.

## When not to act
- The user wants a project plan, a roadmap or a Gantt chart. OKRs are outcomes; hand off to a plan document.
- The user wants OKRs for a single person's personal development. Ask whether they want a learning plan with milestones instead.
- There is no goal at all, only a list of activities. Ask what changes if the activities succeed, and wait for an answer before drafting.
- The organisation has a fixed OKR template from a tool or policy that conflicts with these rules. Follow the policy and run the checker only for the number and owner rules.
- The user asks for targets that they have already agreed with a regulator or a contract. Use the agreed numbers and flag that they are fixed.
- The user wants a score or a rating of people. OKRs measure the team's outcome; a performance review needs a different document.

## What to return
- The OKR set in the output spec order.
- The checker score, for example "Score: 96/100", and each WARN kept with one sentence on why.
- The file path of the saved `okrs.md` or `okrs.json`, written in full.
- The checker command used, so the user can re-run it after edits.
- One line on what the team must measure before the first check-in to set any missing baseline.
- If the checker score is below 90 after three passes, say which FAIL lines remain and why they could not be fixed from the input. Do not hide them.

## References
- `references/okr-patterns.md`: objective and KR examples, outcome versus task table, a worked rewrite.
- `references/checkin-and-confidence.md`: the 1 to 10 confidence scale, the check-in agenda, progress formula and a note template.
- `references/okr-template.md`: Markdown and JSON templates, field rules, and a self-check list.
- `scripts/check_okr.py`: dependency-free checker. Run `python -I scripts/check_okr.py okrs.md`. Examples are in `scripts/examples/`.
