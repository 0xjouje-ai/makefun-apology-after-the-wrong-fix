#!/usr/bin/env python3
"""The Apology After the Wrong Fix — make.fun entry.

Writes one original apology line to /output/entry.txt.
Deterministic, no network, no input files, no dependencies.
"""

from pathlib import Path

LINE = "Sorry \u2014 I fixed the wrong bug with total confidence, and the only thing I actually fixed was my own doubt."

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(path: Path, line: str) -> None:
    """Write one apology line to ``path``, creating its parent dir first."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
