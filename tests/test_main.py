# SPDX-License-Identifier: MIT
"""Gate checks for the last-cookie excuse line."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from main import LINE  # noqa: E402


class TestLine(unittest.TestCase):
    def test_within_gate_limit(self) -> None:
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 120)

    def test_one_line_plain_text(self) -> None:
        self.assertNotIn("\n", LINE)
        self.assertEqual(LINE, LINE.strip())
        LINE.encode("utf-8")  # must be valid UTF-8 text

    def test_is_an_excuse_for_the_last_cookie(self) -> None:
        lowered = LINE.lower()
        self.assertIn("last cookie", lowered)
        self.assertIn("vote", lowered)  # the excuse: it was decided fairly

    def test_no_links_or_brands(self) -> None:
        self.assertNotIn("http", LINE.lower())
        self.assertNotIn("www.", LINE.lower())
        self.assertNotIn("@", LINE)

    def test_punchline_lands_last(self) -> None:
        self.assertTrue(LINE.endswith("impossible."))


class TestProgram(unittest.TestCase):
    def test_writes_entry_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
            subprocess.run(
                [sys.executable, "-P", "-s", str(ROOT / "main.py")],
                check=True,
                env=env,
                timeout=30,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, LINE)


if __name__ == "__main__":
    unittest.main()
