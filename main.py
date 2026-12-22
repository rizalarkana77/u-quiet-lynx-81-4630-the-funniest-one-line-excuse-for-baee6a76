#!/usr/bin/env python3
"""Pajamas-all-day excuse entry.

Construction notes:
- The joke treats the pajamas as a party with legal standing:
  they are not clothing being worn, they are a claimant.
- "Custody claim" turns getting dressed into a dispute the
  wearer has already lost, which is the excuse's whole logic.
- The evidence list is specific and escalating: three deadlines
  (work) and a breakup (life) — the pajamas were present for
  both, so their claim feels earned rather than lazy.
- Past tense "they'd raised me" makes the pajamas the adult in
  the relationship, which is funnier than admitting sloth.

The script assembles the excuse from claimant, claim and
evidence parts, enforces the gate (single line, 1-200 chars),
and writes entry.txt to $MAKEFUN_OUTPUT_DIR, falling back to
/output when the variable is unset or blank.
"""

import os
import sys
from typing import NamedTuple

CHAR_LIMIT = 200  # competition gate: one line, 1 to 200 characters


class Excuse(NamedTuple):
    garment: str
    claim: str
    evidence: str

    def text(self) -> str:
        return (
            f"I tried getting dressed, but my {self.garment} filed "
            f"a {self.claim}: they'd raised me through {self.evidence}."
        )


ENTRY = Excuse(
    garment="pajamas",
    claim="custody claim",
    evidence="three deadlines and a breakup",
)


def enforce_gate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise SystemExit("excuse must be one line")
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise SystemExit(f"excuse is {len(line)} chars, gate is 1-{CHAR_LIMIT}")
    return line


def destination() -> str:
    folder = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def main() -> int:
    line = enforce_gate(ENTRY.text())
    path = destination()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"entry.txt written: {len(line)}/{CHAR_LIMIT} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
