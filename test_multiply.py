import unittest

import multiply


class MultiplyTestCase(unittest.TestCase):
    def test_multiply_23x23(self):
        self.assertEqual(multiply.multiply(23, 23), 529, "Expected 529 for 23 * 23")


if __name__ == "__main__":
    unittest.main()
