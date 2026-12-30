# SPDX-License-Identifier: MIT
"""Print the keys' excuse and write the exact same line to entry.txt."""

import os
from pathlib import Path


def load_line() -> str:
    here = Path(__file__).resolve().parent
    return (here / "line.txt").read_text(encoding="utf-8").strip()


def main() -> None:
    line = load_line()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(line, encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
