#!/usr/bin/env python3
# Copyright (c) 2026 Salman Kothari. You may copy, run and adapt this file for
# your own company. See LICENSE.md.
"""Check the drafts in work/ before you hand them to a founder.

    python3 tools/check_work.py              # checks work/
    python3 tools/check_work.py examples/growing

It looks for three things in every markdown file under the folder:

  1. Template placeholders that were never filled in, like [Company], $[x] or [n].
     Deliberate blanks are fine as long as they say who would know:
     [unknown: the CFO].
  2. Template notes that should have been deleted ("Delete this note"), and
     list items that end in a colon with nothing after them.
  3. Em dashes and a few phrases the voice rules in AGENTS.md ask you to avoid,
     and drafts that run well past one page. These are notes and don't fail the check.

The fact tags are left alone: [founder], [internal], [export], [public],
[computed], [assumption] and [unknown: ...]. It counts [assumption], [unknown: ...] and
[internal] tags per file, so the founder can see how much of each draft is
theirs to confirm. Exit code is 1 if anything in 1 or 2 is found, 0 otherwise.
Standard library only.
"""
import pathlib
import re
import sys

ALLOWED = re.compile(
    r"^\[(founder|internal|export|public|computed|assumption|unknown: [^\]]+|x| )\]$", re.IGNORECASE
)
PLACEHOLDER = re.compile(r"\$?\[[^\]\n]{1,80}\](?!\()")
NOTE = re.compile(r"delete this note", re.IGNORECASE)
EMPTY_FIELD = re.compile(r"^\s*[-*] .+:\s*$")
VOICE = [
    ("—", "em dash"),
    ("self-serve", "say self-service"),
    ("game-chang", "hype"),
    ("best-in-class", "hype"),
    ("not just", "contrast line"),
    ("it's not about", "contrast line"),
    ("here's the thing", "throat-clearing"),
    ("the data tells", "giving agency to a thing"),
]
CONTRAST = re.compile(r"\b(?:isn't|is not|aren't) [^.]{3,60}\. (?:It's|It is|They're) ")
BOLD_LEAD = re.compile(r"^\s*[-*] \*\*[^*]+\.\*\* ")
ONE_PAGE = 700  # words of prose, before tables, code, quoted emails and fact tags
FACT_TAG = re.compile(r"\[(?:founder|internal|export|public|computed|assumption|unknown: [^\]]+)\]", re.IGNORECASE)


def placeholders(line):
    found = []
    for match in PLACEHOLDER.finditer(line):
        text = match.group(0)
        inner = text.lstrip("$")
        if ALLOWED.match(inner):
            continue
        found.append(text)
    return found


def check(path):
    problems, style = [], []
    text = path.read_text(encoding="utf-8")
    in_code = False
    bold_leads = prose_words = 0
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for found in placeholders(line):
            problems.append((number, "unfilled placeholder " + found))
        if NOTE.search(line):
            problems.append((number, "template note still in the file"))
        if EMPTY_FIELD.match(line):
            problems.append((number, "empty field, fill it in or mark it [unknown: who would know]"))
        lowered = line.lower()
        for needle, why in VOICE:
            if needle in lowered:
                style.append((number, why))
        if CONTRAST.search(line):
            style.append((number, "contrast line (it isn't X. It's Y)"))
        if BOLD_LEAD.match(line):
            bold_leads += 1
        if not line.lstrip().startswith(("|", ">")):
            prose_words += len(FACT_TAG.sub("", line).split())
    if bold_leads >= 4:
        style.append((0, f"{bold_leads} bullets open with a bold phrase and a period"))
    if prose_words > ONE_PAGE and path.name not in ("company.md", "README.md"):
        style.append((0, f"long, {prose_words} words of prose against a one-page target of about 600"))
    counts = {
        "assumptions": len(re.findall(r"\[assumption\]", text, re.IGNORECASE)),
        "unknowns": len(re.findall(r"\[unknown: [^\]]+\]", text, re.IGNORECASE)),
        "internal": len(re.findall(r"\[internal\]", text, re.IGNORECASE)),
    }
    return problems, style, counts


def main():
    folder = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "work")
    if len(sys.argv) == 1 and not folder.exists():
        # Run from another directory: look for work/ next to the kit.
        beside_kit = pathlib.Path(__file__).resolve().parent.parent / "work"
        if beside_kit.exists():
            folder = beside_kit
    if not folder.exists():
        print(f"{folder}/ doesn't exist yet. Run the start-here skill first.")
        return 1
    files = sorted(p for p in folder.rglob("*.md"))
    if not files:
        print(f"No markdown files in {folder}/.")
        return 1
    failed = False
    for path in files:
        problems, style, counts = check(path)
        status = "needs work" if problems else "ok"
        print(f"{path}: {status} ({counts['assumptions']} assumptions, {counts['unknowns']} unknowns, "
              f"{counts['internal']} from internal docs)")
        for number, what in problems:
            print(f"  line {number}: {what}")
        for number, what in style:
            print(f"  line {number}: voice, {what}" if number else f"  note: {what}")
        failed = failed or bool(problems)
    if failed:
        print("\nFill in or mark each placeholder as [unknown: who would know], then run this again.")
    return 1 if failed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:  # output was piped to something like head
        sys.exit(0)
