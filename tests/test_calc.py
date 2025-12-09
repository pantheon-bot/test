import unittest

import calc_23x23


class CalculateProductTest(unittest.TestCase):
    def test_calculate_product_returns_expected_value(self) -> None:
        self.assertEqual(calc_23x23.calculate_product(), 529)


if __name__ == "__main__":
    unittest.main()

