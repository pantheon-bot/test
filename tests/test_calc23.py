"""Unit tests for calc23 utility."""

from __future__ import annotations

import pathlib
import subprocess
import sys
import unittest

import calc23


class Calc23TestCase(unittest.TestCase):
    def test_calculate_returns_expected_product(self) -> None:
        self.assertEqual(calc23.calculate(), 529)

    def test_cli_prints_result(self) -> None:
        script = pathlib.Path(__file__).resolve().parents[1] / "calc23.py"
        completed = subprocess.run(
            [sys.executable, str(script)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.stdout.strip(), "529")
        self.assertEqual(completed.stderr, "")


if __name__ == "__main__":
    unittest.main()
