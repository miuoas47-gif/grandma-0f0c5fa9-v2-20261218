#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line.

Writes one sentence (at most 25 words) explaining a modern job to a
grandmother, to entry.txt in the output directory.

The job is content moderator. Instead of describing websites and
policies, the line translates the work into a kitchen scene Grandma
already knows: taking unsuitable pictures and notes off the fridge
before the great-grandkids wander in. The job stays recognisable --
removing dirty pictures and mean comments before children see them --
while the fridge-and-juice image carries the laugh.
"""

import os
from pathlib import Path

LINE = (
    "Grandma, I'm a content moderator: I take dirty pictures and mean "
    "notes off the internet's fridge before the great-grandkids come "
    "in for juice."
)


def output_dir() -> Path:
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return Path(value)
    return Path("/output")


def main() -> int:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
