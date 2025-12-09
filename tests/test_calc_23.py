import subprocess
import sys
from pathlib import Path
import unittest

import calc_23


class TestCalc23(unittest.TestCase):
    def test_multiply_function_returns_expected_value(self) -> None:
        self.assertEqual(calc_23.multiply_23(), 529)

    def test_script_outputs_expected_value(self) -> None:
        script_path = Path(__file__).resolve().parent.parent / "calc_23.py"
        completed = subprocess.run(
            [sys.executable, str(script_path)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(completed.stdout.strip(), "529")


if __name__ == "__main__":
    unittest.main()
