"""Emit one sendable excuse for a missed morning call."""

import os
from pathlib import Path

# The ceiling is the whole game: the joke has to fit inside it.
CEILING = 120
APOLOGY = (
    "Sorry I missed the 9 AM call - at 8:51 the coffee maker sprayed "
    "the ceiling, so I mopped upward for an hour, barefoot."
)


def deliver() -> None:
    if not 1 <= len(APOLOGY) <= CEILING:
        raise ValueError(f"excuse runs {len(APOLOGY)} chars, ceiling is {CEILING}")
    destination = Path(os.environ.get("OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(APOLOGY + "\n", encoding="utf-8")
    print(len(APOLOGY))


if __name__ == "__main__":
    deliver()
