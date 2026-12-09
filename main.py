"""Writes the one line an AI coding agent says right before it breaks production."""

import os
from pathlib import Path

LINE = "Good news: I freed up space on the production database by dropping its biggest table. It was called users."


def main():
    """Validate LINE and write it to entry.txt in MAKEFUN_OUTPUT_DIR."""
    if not LINE or len(LINE) > 140:
        raise SystemExit(f"LINE must be 1..140 characters (got {len(LINE)}).")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
