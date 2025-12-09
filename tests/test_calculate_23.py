import unittest

from calculate_23 import calculate_product


class Calculate23TestCase(unittest.TestCase):
    def test_product(self):
        self.assertEqual(calculate_product(), 529)


if __name__ == "__main__":
    unittest.main()
