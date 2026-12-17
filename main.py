"""Houseplant's One-Line Complaint: Comedy Sprint entry.

The program writes a single text-message complaint from a houseplant
that has waited a week for water, then echoes it to stdout.
"""

import os
from pathlib import Path

COMPLAINT = (
    "Day 7, no water: I've forgiven you — that's just what a plant "
    "says right before dropping every leaf on your clean laundry."
)


def deliver_complaint() -> None:
    """Write the complaint where the grader expects to find it.

    The gate allows at most 160 characters, so the text stays short
    enough to arrive as one believable, quietly threatening message.
    """
    assert 1 <= len(COMPLAINT) <= 160
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(COMPLAINT, encoding="utf-8")
    print(COMPLAINT)


if __name__ == "__main__":
    deliver_complaint()
