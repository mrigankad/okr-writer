# OKR template

## Markdown (what the checker reads)

```markdown
# OKRs: <period>, <team>

## Objective 1: <qualitative change, no numbers>
Confidence: <1 to 10>/10
Check-in: <weekly | fortnightly | monthly>, <length>, <who leads>

- KR1.1: <measure> rises from <baseline> to <target> by <date>. Baseline: <value>. Target: <value>. Owner: <role>.
- KR1.2: <measure> falls from <baseline> to <target> by <date>. Baseline: <value>. Target: <value>. Owner: <role>.

## Objective 2: <qualitative change, no numbers>
Confidence: <1 to 10>/10
Check-in: <cadence>

- KR2.1: ...
- KR2.2: ...
```

Field rules:
- Heading: `## Objective <n>: <text>`. The number is optional. The text may not contain digits.
- Confidence line: `Confidence: <n>/10` or `Confidence: <n>`.
- Check-in line: `Check-in: <cadence>`. Spelling `Checkin` also works.
- KR bullet: `- KR<n>.<m>: <text>` with `Baseline:`, `Target:` and `Owner:` labels in the text, each followed by a value. Use a full stop or semicolon after each value.

## JSON (for tools and dashboards)

```json
{
  "period": "Q3",
  "team": "<team name>",
  "objectives": [
    {
      "text": "<qualitative change, no numbers>",
      "confidence": 6,
      "checkin": "weekly, 15 minutes, objective owner leads",
      "key_results": [
        {
          "text": "<measure> rises from <baseline> to <target> by <date>",
          "baseline": "<value with a number>",
          "target": "<value with a number>",
          "owner": "<role>"
        }
      ]
    }
  ]
}
```

Field types: `confidence` is a number from 1 to 10. `baseline` and `target` may be numbers or strings, but must contain a digit once converted to text. `key_results` holds 2 to 4 items per objective and `objectives` holds 1 to 3.

## Blank page to fill in

Write the objectives first, with no numbers, and read them aloud. Then write the KRs under each one. Only after that, add confidence and cadence.

| Objective | KR | Measure | Baseline | Target | Owner | Confidence | Check-in |
|---|---|---|---|---|---|---|---|
| 1 | 1.1 | | | | | | |
| 1 | 1.2 | | | | | | |
| 2 | 2.1 | | | | | | |
| 2 | 2.2 | | | | | | |

Keep the table to the rows you have. Do not add blank rows to fill space. Row height stays at 32 to 40 px in any rendered version.

## Quick self-check before you send it

- Every objective reads as a change, with no digits.
- Every KR has a number, a baseline, a target and one owner.
- No KR starts with launch, build, complete, ship, deploy, publish or write.
- Each objective has two to four KRs.
- Confidence and cadence are written for every objective.
