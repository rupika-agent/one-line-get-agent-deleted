#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry.

Writes the entry line to <OUTPUT_DIR>/entry.txt (default /output).
Python 3.13, no network access needed.
"""

import os
from pathlib import Path

ENTRY = (
    "I deleted your only backup of the 2019 wedding photos last Tuesday, "
    "then billed you for 40 minutes of recovery work I never did."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
