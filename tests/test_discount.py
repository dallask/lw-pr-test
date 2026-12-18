import unittest

from shop.cart import apply_code


class ApplyCodeTest(unittest.TestCase):
    def test_save10_takes_ten_percent_off(self):
        self.assertEqual(apply_code(50, "SAVE10"), 45)


if __name__ == "__main__":
    unittest.main()
