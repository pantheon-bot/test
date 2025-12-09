import subprocess
import sys
from pathlib import Path
import unittest


class TestCalc23x23(unittest.TestCase):
    def test_compute_returns_expected_value(self) -> None:
        import calc_23x23

        self.assertEqual(calc_23x23.compute(), 529)

    def test_script_outputs_result(self) -> None:
        script_path = Path(__file__).with_name("calc_23x23.py")
        completed = subprocess.run(
            [sys.executable, str(script_path)],
            check=True,
            capture_output=True,
            text=True,
        )
        self.assertIn("529", completed.stdout.strip())


if __name__ == "__main__":
    unittest.main()
