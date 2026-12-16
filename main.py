#!/usr/bin/env python3
"""Entry: Kitchen Candle, inspired-by Mahogany Teakwood.

An original home blend from the public notes only: rich
mahogany, black teakwood, dark oak and frosted lavender.
Amounts are weighable and sum to one pourable candle:
200 g soy wax plus 16 g fragrance (8 percent load).
Lavender stays a frosted top accent at under a tenth of
the fragrance, so the woods lead and it never reads as
a lavender candle; temperatures are the usual soy
melt/add/pour windows a first-timer can hit with a
kitchen thermometer.
"""

import os
import sys
from pathlib import Path

MAX_LENGTH = 1000

LINES = [
    "Dark Library, an original inspired-by candle (one 70 mm jar, about 216 g).",
    "You need: 200 g soy wax flakes; fragrance oils 16 g total (8% load) - mahogany 6 g, black teakwood 5 g, dark oak 3.5 g, frosted lavender 1.5 g; one CD-14 cotton wick, stuck to the jar base and held centred.",
    "1. Melt wax in a jug in a pan of simmering water to 75C, stirring; never melt over direct flame.",
    "2. Off the heat, cool to 65C, add all 16 g fragrance, stir slowly 2 minutes so it binds instead of pooling.",
    "3. Pour at 55-60C in one slow stream, tap the jar to release bubbles, keep the wick centred while it sets.",
    "4. Cool undisturbed 24 hours, trim wick to 5 mm, then cure 7-10 days before first burn; soy needs the wait for scent throw.",
    "Burn safety: burn on a heatproof surface away from curtains, max 4 hours at a time, and stop using it when 10 mm of wax remains.",
]

ENTRY_STRING = "\n".join(LINES)


def validate(entry: str) -> None:
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(f"entry is {len(entry)} characters, limit is {MAX_LENGTH}")


def output_directory() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
