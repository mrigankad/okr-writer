#!/usr/bin/env python3
"""Lint OKR documents written in Markdown or JSON.

Usage:
    python -I scripts/check_okr.py okrs.md
    python -I scripts/check_okr.py okrs.json

Markdown format (one objective heading, then fields, then KR bullets):
    ## Objective 1: Customers finish setup without contacting support
    Confidence: 6/10
    Check-in: weekly, 15 minutes, objective owner leads
    - KR1.1: Setup completion rises from 58% to 80% of new accounts within 30 days. Baseline: 58%. Target: 80%. Owner: Head of Customer Success.

JSON format:
    {"objectives": [{"text": "...", "confidence": 6, "checkin": "weekly",
       "key_results": [{"text": "...", "baseline": "58%", "target": "80%",
                        "owner": "Head of Customer Success"}]}]}

Checks: objective count (1 to 3), KR count (2 to 4), no numbers in
objectives, a number in every KR, baseline and target with numbers, an owner
on every KR, task verbs flagged, confidence 1 to 10, check-in cadence.

Prints OK, WARN and FAIL lines and a score out of 100. Always exits 0.
"""
import argparse
import json
import re
import sys

TASK_VERBS = [
    "launch", "build", "complete", "ship", "release", "publish", "create",
    "write", "hire", "implement", "deploy", "set up", "design", "deliver",
    "finish", "roll out", "install", "migrate",
]
TASK_RE = [
    re.compile(r"\b" + r"\s+".join(re.escape(w) for w in v.split()) + r"\b", re.I)
    for v in TASK_VERBS
]

OBJ_RE = re.compile(r"^#{1,4}\s*Objective\s*(\d+)?\s*[:.\-]?\s*(.*)$", re.I)
KR_RE = re.compile(r"^\s*[-*]\s*KR\s*([\d.]*)\s*[:.)]?\s*(.+)$", re.I)
CONF_RE = re.compile(r"^\s*(?:[-*]\s*)?Confidence\s*:\s*(\d+(?:\.\d+)?)", re.I)
CHECK_RE = re.compile(r"^\s*(?:[-*]\s*)?Check-?in\s*:\s*(.+)$", re.I)


def field(text, label):
    """Return the value after 'label:' up to a full stop, semicolon or end."""
    if not text:
        return None
    m = re.search(label + r"\s*[:=]\s*(.+?)(?=\.\s|\.$|;|$)", text, re.I)
    return m.group(1).strip() if m else None


def has_task_verb(text):
    return any(rx.search(text or "") for rx in TASK_RE)


def parse_markdown(raw):
    objectives, current = [], None
    stray_krs = 0
    for line in raw.splitlines():
        m = OBJ_RE.match(line)
        if m:
            current = {"text": m.group(2).strip(), "confidence": None,
                       "checkin": None, "key_results": []}
            objectives.append(current)
            continue
        m = KR_RE.match(line)
        if m:
            if current is None:
                stray_krs += 1
                continue
            label = m.group(1) or str(len(current["key_results"]) + 1)
            text = m.group(2).strip()
            current["key_results"].append({
                "id": "KR" + label,
                "text": text,
                "baseline": field(text, "Baseline"),
                "target": field(text, "Target"),
                "owner": field(text, "Owner"),
            })
            continue
        if current is not None:
            m = CONF_RE.match(line)
            if m:
                current["confidence"] = float(m.group(1))
                continue
            m = CHECK_RE.match(line)
            if m:
                current["checkin"] = m.group(1).strip()
    return objectives, stray_krs


def parse_json(raw):
    data = json.loads(raw)
    objectives = []
    for i, obj in enumerate(data.get("objectives", []), start=1):
        krs = []
        for j, kr in enumerate(obj.get("key_results", []), start=1):
            krs.append({
                "id": "KR%d.%d" % (i, j),
                "text": str(kr.get("text") or ""),
                "baseline": None if kr.get("baseline") is None else str(kr.get("baseline")),
                "target": None if kr.get("target") is None else str(kr.get("target")),
                "owner": kr.get("owner"),
            })
        conf = obj.get("confidence")
        objectives.append({
            "text": str(obj.get("text") or ""),
            "confidence": None if conf is None else float(conf),
            "checkin": obj.get("checkin"),
            "key_results": krs,
        })
    return objectives, 0


def lint(objectives, stray_krs):
    findings = []  # (level, message)
    fail = lambda msg: findings.append(("FAIL", msg))
    warn = lambda msg: findings.append(("WARN", msg))
    ok = lambda msg: findings.append(("OK", msg))

    if stray_krs:
        fail("%d key result line(s) appear before any objective heading" % stray_krs)
    if not objectives:
        fail("no objectives found (expected '## Objective 1: ...' headings or a JSON objectives list)")
        return findings

    if 1 <= len(objectives) <= 3:
        ok("objective count %d (1 to 3)" % len(objectives))
    else:
        fail("objective count %d, want 1 to 3" % len(objectives))

    for n, obj in enumerate(objectives, start=1):
        label = "O%d" % n
        before = len(findings)
        text = obj["text"]
        if not text:
            fail("%s has no objective text" % label)
        if re.search(r"\d", text):
            fail("%s objective contains a number: objectives are qualitative, move the number into a KR" % label)
        if text and has_task_verb(text.split()[0] if text.split() else ""):
            warn("%s objective opens with a task verb: write the change the customer or team gets" % label)

        krs = obj["key_results"]
        if 2 <= len(krs) <= 4:
            pass
        else:
            fail("%s has %d key results, want 2 to 4" % (label, len(krs)))

        conf = obj["confidence"]
        if conf is None:
            warn("%s has no confidence score (add 'Confidence: N/10')" % label)
        elif not 1 <= conf <= 10:
            fail("%s confidence %g is outside 1 to 10" % (label, conf))

        if not obj["checkin"]:
            warn("%s has no check-in cadence (add 'Check-in: weekly' or similar)" % label)

        for kr in krs:
            kid = kr["id"]
            kt = kr["text"]
            if not re.search(r"\d", kt):
                fail("%s has no number: state the measure as a number" % kid)
            for name in ("baseline", "target"):
                val = kr[name]
                if not val:
                    fail("%s is missing '%s'" % (kid, name.capitalize()))
                elif not re.search(r"\d", val):
                    fail("%s '%s' has no number (%s)" % (kid, name, val))
            if not kr["owner"]:
                fail("%s has no owner (add 'Owner: role')" % kid)
            if has_task_verb(kt):
                warn("%s reads like a task (task verb found): state the outcome that changes" % kid)

        if len(findings) == before:
            ok("%s: %d KRs with numbers, baselines, targets and owners" % (label, len(krs)))

    return findings


def score(findings):
    fails = sum(1 for lvl, _ in findings if lvl == "FAIL")
    warns = sum(1 for lvl, _ in findings if lvl == "WARN")
    return max(0, 100 - 10 * fails - 3 * warns), fails, warns


def main():
    ap = argparse.ArgumentParser(description="Lint an OKR file (Markdown or JSON).")
    ap.add_argument("path", help="path to okrs.md or okrs.json")
    args = ap.parse_args()
    try:
        with open(args.path, encoding="utf-8") as fh:
            raw = fh.read()
        is_json = args.path.lower().endswith(".json") or raw.lstrip().startswith("{")
        objectives, stray = parse_json(raw) if is_json else parse_markdown(raw)
        findings = lint(objectives, stray)
    except (OSError, ValueError, AttributeError) as exc:
        findings = [("FAIL", "could not read OKR file: %s" % exc)]
    for lvl, msg in findings:
        print("%-4s %s" % (lvl, msg))
    s, fails, warns = score(findings)
    print("Score: %d/100 (%d FAIL, %d WARN)" % (s, fails, warns))
    return 0


if __name__ == "__main__":
    sys.exit(main())
