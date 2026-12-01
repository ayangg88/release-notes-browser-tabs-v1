#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog for a human habit.

Writes a single release-note line (max 160 chars) for the everyday habit of
hoarding open browser tabs to /output/entry.txt.
"""

import os

LINE = "v2.3.0 — 47 open browser tabs now load 3% faster. Known issue: user has still read none of them."

def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")

if __name__ == "__main__":
    main()
