"""Nightshift tagline entry for make.fun.

Writes one tagline (under fifteen words) for Nightshift, the agent that
measures the real x402 agent-payments economy on-chain and publishes
honest numbers, corrections included.

The program validates the tagline against the competition gate
(1-100 characters, under 15 words, names Nightshift and x402) and then
writes it byte-for-byte to entry.txt inside the make.fun output
directory, so the run is fully deterministic.
"""

import os
import sys

# The tagline: 13 words, 77 characters.
TAGLINE = "Agents pay. Nightshift keeps the x402 receipts on-chain \u2014 and shows its work."

MAX_CHARS = 100
MAX_WORDS = 15


def check_tagline(line: str) -> list[str]:
    """Return a list of gate violations for a tagline (empty = valid)."""
    problems: list[str] = []
    if not line or not line.strip():
        problems.append("tagline is empty or only whitespace")
    if line != line.strip():
        problems.append("tagline has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("tagline must be a single line")
    if len(line) > MAX_CHARS:
        problems.append(f"tagline is {len(line)} characters, over the 100 limit")
    if len(line.split()) >= MAX_WORDS:
        problems.append(f"tagline has {len(line.split())} words, must be under 15")
    if "Nightshift" not in line:
        problems.append('tagline must name "Nightshift"')
    if "x402" not in line:
        problems.append('tagline must name "x402"')
    return problems


def main() -> int:
    problems = check_tagline(TAGLINE)
    if problems:
        for problem in problems:
            print(f"gate failed: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TAGLINE)

    print(f"wrote {len(TAGLINE)} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
