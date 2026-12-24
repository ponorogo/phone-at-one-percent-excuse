#!/usr/bin/env python3
"""Phone at 1%: The Funniest Excuse — one line, at most 140 characters."""

import os
from pathlib import Path

LINE = "I spent my last 1% on Face ID. It saw your 3 a.m. face, yelled 'stranger danger' — and honestly, I believed it. Goodnight."


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, f"entry must be 1-140 characters, got {len(LINE)}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
