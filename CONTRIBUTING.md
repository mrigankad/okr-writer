# Contributing

## Adding a task verb
1. Add the verb (or a short phrase, such as "roll out") to `TASK_VERBS` in `scripts/check_okr.py`.
2. Check it on a KR that should pass. Words that are also outcomes (for example "publish" in "publish rate") need a note in `references/okr-patterns.md`, not a change to the list.
3. Run the examples below. The sample must still score 100.

## Changing the format
The checker reads `## Objective n:`, `Confidence:`, `Check-in:` and `- KRn.m:` lines, with `Baseline:`, `Target:` and `Owner:` labels inside the KR text. If you change a label, change `references/okr-template.md` in the same commit.

## Testing the checker
```sh
python -I scripts/check_okr.py scripts/examples/okr.sample.md
python -I scripts/check_okr.py scripts/examples/okr.sample.json
python -I scripts/check_okr.py scripts/examples/okr.bad.md
```

The two samples must score 100. The bad file must show FAIL lines and a low score.

## Style
Plain words, no em or en dashes, no monospace display faces in any example. Examples are written fresh, not copied from client work.
