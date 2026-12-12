#!/usr/bin/env python3
"""The Houseplant's Long Memory: writes /output/entry.txt."""
from pathlib import Path

LINE = "Nothing to worry about: only the third leaf has gone, and the soil has been dry since the 4th."


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()