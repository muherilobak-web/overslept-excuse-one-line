#!/usr/bin/env python3
"""Left Behind by Me — a one-line oversleeping excuse."""

import os
from pathlib import Path

EXCUSE = "My alarm woke my dream self, who got ready and commuted without me."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(EXCUSE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
