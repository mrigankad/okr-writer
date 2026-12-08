<p align="center"><img src="assets/logo.png" width="88" alt="okr-writer logo"></p>
<h1 align="center">okr-writer</h1>
<p align="center">Turns goals into OKRs: plain objectives and key results with a baseline, a target and an owner.</p>
<p align="center"><a href="https://github.com/mrigankad/okr-writer/releases"><img src="https://img.shields.io/github/v/release/mrigankad/okr-writer?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="okr-writer"></p>
## What it does
Turns a goal or a rough list of plans into OKRs: one to three qualitative objectives, two to four key results each, with baseline, target and owner, plus a confidence score and a check-in cadence. Runs a checker that lints OKR Markdown or JSON: key result count, numbers and baselines, task verbs, numbers inside objectives. Use when someone says "OKR", "okrs for", "objectives and key results", "key results for", "set quarterly goals", "write the goals for Q", or pastes a goal and asks for measurable outcomes.

## How it works
1. **Get the goal in one sentence.** Ask what changes for customers, the team or the business if this works. If the answer is a launch date, ask again.
2. **Write the objectives first, with no numbers.** Draft three, keep the best one or two. Read each aloud. It should describe a change a stranger could picture.
3. **Pull outcomes from the task list.** For each planned task, ask "what number moves if this task succeeds?" Write that number down. If none moves, the task is an input and belongs in the project plan.
4. **Write two to four KRs per objective.** Each has the measure, the baseline, the target, the date and an owner. Use `references/okr-patterns.md` for weak and strong examples.
5. **Set confidence and cadence.** Score each objective from the evidence available today. Pick a cadence: weekly, fortnightly or monthly.
6. **Save the set** as `okrs.md` (or `okrs.json`) in the template format.
7. **Run the checker and fix.** `python -I scripts/check_okr.py okrs.md`. Fix every FAIL first. Read each WARN and either fix it or keep it with a one-line reason. Repeat until there are no FAILs and the score is at least 90.
8. **Send the set to each KR owner** and ask them to confirm the baseline and the target in writing. A KR the owner has not seen is a draft.
9. **Return the set** with the checker output and the list of kept WARNs.

## Install
```sh
git clone https://github.com/mrigankad/okr-writer ~/.claude/skills/okr-writer
```
Restart Claude Code, then ask for it by name or run `/okr-writer`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_okr.py scripts/examples/okr.bad.md
```

## The rules (16)
| # | Rule |
|---|---|
| 1 | Objectives describe change, not work |
| 2 | Keep numbers out of objectives |
| 3 | Two to four key results, never one |
| 4 | Every KR has a number |
| 5 | Baseline and target are both numbers |
| 6 | One owner per KR |
| 7 | Outcomes, not tasks |
| 8 | Task verbs are a warning, not a verdict |
| 9 | Baselines come from data |
| 10 | Confidence comes from evidence |
| 11 | Cadence is written, not implied |
| 12 | Fewer objectives, sharper focus |
| 13 | Numbers that are not outcomes are inputs |
| 14 | No padding to reach four KRs |
| 15 | Plain words in the set |
| 16 | Check before you send |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/checkin-and-confidence.md` | checkin and confidence |
| `references/okr-patterns.md` | okr patterns |
| `references/okr-template.md` | okr template |
| `scripts/check_okr.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
