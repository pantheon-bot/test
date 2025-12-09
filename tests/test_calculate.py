import contextlib
import io
import unittest

import calculate


class CalculateScriptTestCase(unittest.TestCase):
    def test_multiply_returns_expected_product(self):
        self.assertEqual(calculate.multiply(), 529)

    def test_main_prints_the_product(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            calculate.main()
        self.assertEqual(buffer.getvalue().strip(), "529")


if __name__ == "__main__":
    unittest.main()
