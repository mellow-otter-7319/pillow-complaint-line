#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write the entry line to /output/entry.txt.

Deterministic and offline, Python standard library only. Falls back
to ./output/entry.txt when /output is not writable, and honours
MAKEFUN_OUTPUT_DIR when set.
"""

import os
from pathlib import Path

LINE = "For nine years I've caught your 3:14 a.m. drool without a word, but last Tuesday you flipped me to the cold side, whispered 'sorry, Mara,' and I am not Mara."
LIMIT = 160


def main() -> None:
    assert 1 <= len(LINE) <= LIMIT - 1, len(LINE)
    assert "\n" not in LINE
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(Path(env_dir))
    candidates.extend([Path("/output"), Path("output")])
    for base in candidates:
        try:
            base.mkdir(parents=True, exist_ok=True)
            (base / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            print(LINE)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
