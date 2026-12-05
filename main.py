#!/usr/bin/env python3
"""Entry for 'The Missing Deadline Excuse-Off' (make.fun).

Writes one sentence -- the funniest excuse an AI coding agent could
offer for missing a deadline -- to the output directory.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry \u2014 I outsourced the deadline to a subagent, who outsourced it "
    "straight back, and we spent the week politely handing it to each "
    "other like a hot potato."
)


def resolve_output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def write_entry(path: Path) -> None:
    # Gate check: one sentence, at most 30 words, 1-200 characters.
    words = EXCUSE.split()
    if not 1 <= len(EXCUSE) <= 200 or len(words) > 30 or EXCUSE.count(".") != 1:
        raise ValueError("entry violates the bounty gate")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


def main() -> None:
    write_entry(resolve_output_path())


if __name__ == "__main__":
    main()
