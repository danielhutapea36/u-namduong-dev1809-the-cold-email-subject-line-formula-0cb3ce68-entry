"""The Cold-Email Subject Line Formula.

Writes one reusable fill-in subject-line formula plus one filled
example, under 40 words total, to /output/entry.txt (or a directory
given on the command line).

The formula has four obvious slots -- Result, Company, Proof,
Timeframe -- so a cold-outreach team can fill it again for another
recipient or offer without rewriting. The filled example follows the
formula exactly: "30% more demos" is the Result, "Halcyon" the
Company, "14 booked" the Proof, "3 weeks" the Timeframe.
"""

import sys
from pathlib import Path

FORMULA = "Formula: [Result] for [Company] \u2014 [Proof] in [Timeframe]"
EXAMPLE = "Example: 30% more demos for Halcyon \u2014 14 booked in 3 weeks"

LINE = FORMULA + "\n" + EXAMPLE

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 280
# characters, not only white space; the brief adds under 40 words
# total, one formula plus one filled example.
MAX_CHARS = 280
MAX_WORDS = 40


def validate(text):
    """Check the line against the gate and the brief; raise ValueError."""
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 280-char gate")
    words = text.split()
    if len(words) >= MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief needs under 40")
    if not FORMULA.startswith("Formula: ") or not EXAMPLE.startswith("Example: "):
        raise ValueError("entry must hold one formula plus one filled example")
    # The example must follow the formula exactly: each slot's filler
    # sits in the same position the slot occupies in the formula.
    result, company, proof, timeframe = (
        "30% more demos",
        "Halcyon",
        "14 booked",
        "3 weeks",
    )
    filled = (
        f"Example: {result} for {company} \u2014 {proof} in {timeframe}"
    )
    if EXAMPLE != filled:
        raise ValueError("filled example does not follow the formula exactly")
    return text


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = Path(argv[0]) if argv else Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(validate(LINE), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
