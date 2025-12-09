import pathlib
import subprocess
import sys
import unittest

import calc23


class Calc23Tests(unittest.TestCase):
    def test_multiply_23_returns_expected_value(self):
        self.assertEqual(calc23.multiply_23(), 529)

    def test_cli_outputs_expected_value(self):
        repo_root = pathlib.Path(__file__).resolve().parent.parent
        script_path = repo_root / "calc23.py"
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout.strip(), "529")


if __name__ == "__main__":
    unittest.main()
