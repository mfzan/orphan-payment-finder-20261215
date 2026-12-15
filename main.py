#!/usr/bin/env python3
"""Emit the orphan-payment finder entry text.

The program is deliberately boring: all the cleverness lives in
one spreadsheet formula, and this script just writes the card
that explains it to /output/entry.txt, byte for byte, every run.
"""

import os

FORMULA = '=IFERROR(FILTER(A2:A,(A2:A<>"")*ISNA(MATCH(A2:A,D2:D,0))),"All matched ✓")'

SECTIONS = (
    "Orphan-payment finder (Google Sheets)",
    "Paste this in F2 — it spills downward on its own:",
    FORMULA,
    "",
    "Use it when A holds payment IDs received and D holds IDs already "
    "in your ledger: you get only the payments missing from D, "
    "instead of eyeballing both lists.",
    "",
    "Tiny example",
    "A payments | D ledger",
    "P-101      | P-101",
    "P-102      | P-103",
    "P-103      |",
    "P-104      |",
    "F spills: P-102, then P-104 (one per row).",
    "Nothing missing? F shows just: All matched ✓",
    "",
    "Looks wrong? Check these first:",
    "- Both ranges on this sheet, or prefix each with SheetName!.",
    '- Stray spaces: "P-102 " is not "P-102". Clean IDs with TRIM.',
    '- Mixed types: text "102" never matches the number 102.',
    "- Empty cells in A are skipped on purpose, not reported.",
    "- A duplicate ID in A lists twice — chase it, it is real.",
    "- #N/A from MATCH just means \"not in D\" — ISNA collects those "
    "rows. FILTER errors only when none are missing; IFERROR swaps "
    "that error for the All matched line.",
)

ENTRY = "\n".join(SECTIONS)
LIMIT = 1000


def check(text):
    """Refuse to ship a card that breaks the gate's size rule."""
    if not text.strip():
        raise ValueError("entry is blank")
    if len(text) > LIMIT:
        raise ValueError(f"entry runs {len(text)} chars, limit is {LIMIT}")
    if FORMULA not in text:
        raise ValueError("the formula went missing from the card")
    text.encode("utf-8")
    return text


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(check(ENTRY))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
