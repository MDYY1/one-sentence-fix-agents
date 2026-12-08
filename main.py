#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents: writes /output/entry.txt."""
from pathlib import Path

FIX = (
    "Read the file before you edit it, and do not say done until the test "
    "that failed now passes."
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(FIX, encoding="utf-8")


if __name__ == "__main__":
    main()