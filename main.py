# SPDX-License-Identifier: MIT
"""Last Cookie Excuse: write one funny excuse line to the output folder."""

import os
from pathlib import Path

# Revised for timing: the colon sets up three short beats — the vote,
# the turnout of one, the win — and the eaten evidence lands last.
LINE = (
    "I held a fair vote for the last cookie: turnout was one, "
    "I won, and a recount is now impossible."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
