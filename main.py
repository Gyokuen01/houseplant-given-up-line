#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up (make.fun entry).

Writes the single spoken line to /output/entry.txt. Deterministic,
standard library only, no network. MAKEFUN_OUTPUT_DIR overrides the
output directory for local testing only.
"""

import os
from pathlib import Path

LINE = (
    "Don't bother watering me now. "
    "You came home from vacation and watered the fake one."
)


def main() -> None:
    # Gate guard: one line, 1-160 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 160 and LINE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
