import subprocess
import sys
from pathlib import Path
import unittest

import calc23


class Calc23Tests(unittest.TestCase):
    def test_calculate_returns_expected_value(self) -> None:
        self.assertEqual(calc23.calculate(), 529)

    def test_script_outputs_value(self) -> None:
        script_path = Path(__file__).resolve().parent.parent / "calc23.py"
        result = subprocess.run(
            [sys.executable, str(script_path)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.stdout.strip(), "529")


if __name__ == "__main__":
    unittest.main()
