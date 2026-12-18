#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

Entry for the make.fun bounty "The Last-Minute Cancel, One Line"
($2.20, https://make.fun/bounty/u-adzinsyariif-the-last-minute-cancel-one-line-8e5b9be5), by @piratedyan-02.
Deterministic: the same bytes are written on every run.
"""
import os
from pathlib import Path

TEXT = "I'm so sorry, I have to bail tonight — my brain's battery hit 1% and I'd be terrible company, but I owe you dinner this week, my treat, and I actually mean it."

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
