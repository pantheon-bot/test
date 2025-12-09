import unittest

from calculate_23 import calculate_product


class Calculate23Tests(unittest.TestCase):
    def test_product_is_529(self):
        self.assertEqual(calculate_product(), 529)


if __name__ == "__main__":
    unittest.main()
