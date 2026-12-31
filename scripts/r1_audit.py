#!/usr/bin/env python3
"""QA gate for the R1 Stage 1 checkpoint (Form A / Form B / diagnosis set).

Checks, per form file:
  1. Answer-length bias      : share of items whose correct option is the ONLY longest
                               must be <= 15%, and ratio(correct / median others) <= 1.6
  2. Letter balance          : |count(letter) - n/4| <= 1, no run of 3+ same letters
  3. Coverage                : every unit tag appears >= 3 times per form
  4. Answer integrity        : callout letter matches an existing option, and the
                               callout explains the other three letters
  5. Hygiene                 : no pre-checked boxes, tables well formed, no broken wikilinks
Exit code 0 = publish allowed.
"""
from __future__ import annotations

import os
import re
import statistics
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.dirname(ROOT)
UNIT_DIR = os.path.join(VAULT, "Topic", "14 - R1 Stage 1 Review Checkpoint — Đã tối ưu")

FORM = {"coverage": True, "unit_tags": True, "letter_tol": 1}
DIAG = {"coverage": False, "unit_tags": False, "letter_tol": 2}

FORMS = {
    "Form A": (os.path.join(UNIT_DIR, "R1-01 Stage 1 Comprehensive Retrieval Review.md"), FORM),
    "Form B": (os.path.join(UNIT_DIR, "R1-03 Stage 1 Retest — Form B.md"), FORM),
    "Diagnosis": (os.path.join(UNIT_DIR, "R1-02 Stage 1 Self-Assessment & Mastery Checkpoint.md"), DIAG),
}

MAX_UNIQUE_LONGEST = 0.15
MAX_RATIO = 1.6
MIN_PER_UNIT = 3
UNITS = ["F01", "T01", "F02", "T06", "F03", "T05", "F04",
         "T03", "F11", "T02", "T04", "T09", "T08"]


def parse(path: str):
    text = open(path, encoding="utf-8").read()
    parts = re.split(r"\*\*Q(\d+)\.\*\*", text)
    items = []
    for i in range(1, len(parts), 2):
        num, body = parts[i], parts[i + 1]
        opts = dict(re.findall(r"- \*\*([A-D])\.\*\* (.+)", body))
        m = re.search(r"> \[!note\]- 👆 Bấm xem đáp án\n> \*\*([A-D])[.\s]", body)
        if len(opts) != 4 or not m:
            continue
        callout = body.split("[!note]- 👆 Bấm xem đáp án", 1)[1]
        callout = callout.split("\n**Q", 1)[0]
        unit = re.search(r"Unit:\s*\**([A-Z]\d{2}|I\d|P\d)", callout)
        items.append({
            "num": int(num),
            "opts": opts,
            "ans": m.group(1),
            "callout": callout,
            "unit": unit.group(1) if unit else None,
        })
    return text, items


def check_form(name: str, path: str, opts: dict | None = None) -> list[str]:
    opts = opts or FORM
    problems: list[str] = []
    if not os.path.exists(path):
        return [f"{name}: file not found -> {path}"]
    text, items = parse(path)

    if not items:
        return [f"{name}: no parsable MCQ found"]

    # --- 1. length bias
    unique_longest = 0
    ratios = []
    offenders = []
    for it in items:
        lengths = {k: len([w for w in v.split() if re.search(r"[A-Za-z0-9]", w)])
                   for k, v in it["opts"].items()}
        mx = max(lengths.values())
        longest = [k for k, v in lengths.items() if v == mx]
        others = [v for k, v in lengths.items() if k != it["ans"]]
        med = statistics.median(others) or 1
        if med < 4:            # label-choice items (e.g. "Form" vs "Collocation"):
            continue           # word-count bias is not meaningful, skip both tests
        ratio = lengths[it["ans"]] / med
        ratios.append(ratio)
        if len(longest) == 1 and longest[0] == it["ans"]:
            unique_longest += 1
            offenders.append(it["num"])
        if ratio > MAX_RATIO:
            problems.append(f"{name} Q{it['num']}: answer length ratio {ratio:.2f} > {MAX_RATIO}")
    share = unique_longest / len(items)
    if share > MAX_UNIQUE_LONGEST:
        problems.append(
            f"{name}: {unique_longest}/{len(items)} items ({share:.1%}) have the answer as the "
            f"ONLY longest option (limit {MAX_UNIQUE_LONGEST:.0%}) -> {offenders}"
        )

    # --- 2. letter balance
    counts = Counter(it["ans"] for it in items)
    n = len(items)
    for letter in "ABCD":
        if abs(counts.get(letter, 0) - n / 4) > opts["letter_tol"]:
            problems.append(f"{name}: letter {letter} used {counts.get(letter,0)}x of {n}")
    seq = "".join(it["ans"] for it in items)
    if re.search(r"(.)\1\1", seq):
        problems.append(f"{name}: 3+ consecutive answers with the same letter")

    # --- 3. coverage
    per_unit = Counter(it["unit"] for it in items if it["unit"])
    missing_tag = [it["num"] for it in items if not it["unit"]]
    if missing_tag and opts["unit_tags"]:
        problems.append(f"{name}: items without a Unit tag in the answer callout -> {missing_tag}")
    for unit in (UNITS if opts["coverage"] else []):
        if per_unit.get(unit, 0) < MIN_PER_UNIT:
            problems.append(f"{name}: unit {unit} has {per_unit.get(unit,0)} item(s), need {MIN_PER_UNIT}")

    # --- 4. answer integrity
    for it in items:
        if it["ans"] not in it["opts"]:
            problems.append(f"{name} Q{it['num']}: callout letter {it['ans']} has no option")
            continue
        for other in "ABCD":
            if other == it["ans"]:
                continue
            if not re.search(rf"\b{other}\b", it["callout"]):
                problems.append(f"{name} Q{it['num']}: callout never mentions option {other}")

    # --- 5. hygiene
    if re.search(r"- \[x\]", text, re.I):
        problems.append(f"{name}: pre-checked checkbox found")
    lines = text.split("\n")
    block, start = [], 0
    for i, line in enumerate(lines + [""]):
        if line.strip().startswith("|"):
            if not block:
                start = i
            block.append(line)
        else:
            if len(block) >= 2:
                widths = {len(re.findall(r"(?<!\\)\|", b)) for b in block}
                if len(widths) > 1:
                    problems.append(f"{name}: table starting line {start+1} has ragged columns")
            block = []

    known = {f[:-3] for root, _dirs, files in os.walk(VAULT) for f in files
             if f.endswith(".md") and ".git" not in root}
    for link in re.findall(r"\[\[([^\]]+)\]\]", text):
        target = link.split("|")[0].split("#")[0].strip().rstrip("\\")
        if target and target not in known:
            problems.append(f"{name}: broken wikilink [[{target}]]")

    integrated = sum(1 for it in items if it["unit"] and not it["unit"][0] == "F" and not it["unit"][0] == "T" or (it["unit"] or "").startswith(("I", "P")))
    print(f"\n{name}: {len(items)} items | answer letters {dict(sorted(counts.items()))} "
          f"| only-longest {unique_longest} ({share:.1%}) "
          f"| mean ratio {(statistics.mean(ratios) if ratios else 0):.2f} | integrated {integrated}")
    return problems


def main() -> int:
    problems: list[str] = []
    forms = FORMS
    if len(sys.argv) > 1:                      # pre-flight: check files before writing
        forms = {os.path.basename(a): (a, FORM) for a in sys.argv[1:]}
    for name, (path, opts) in forms.items():
        problems += check_form(name, path, opts)

    if problems:
        print("\nFAILED CHECKS")
        for p in problems:
            print(" -", p)
        return 1
    print("\nAll gates passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
