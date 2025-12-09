import subprocess
import sys
import unittest
from pathlib import Path


def script_path() -> Path:
    """Return the path to the calculation script."""
    return Path(__file__).resolve().parent / "calculate_23.py"


class Calculate23Tests(unittest.TestCase):
    def test_calculate_function(self) -> None:
        from calculate_23 import calculate_product  # noqa: PLC0415

        self.assertEqual(calculate_product(), 529)

    def test_cli_output(self) -> None:
        result = subprocess.run(
            [sys.executable, str(script_path())],
            check=True,
            capture_output=True,
            text=True,
        )

        self.assertEqual(result.stdout.strip(), "23 * 23 = 529")
        self.assertEqual(result.returncode, 0)


if __name__ == "__main__":
    unittest.main()
