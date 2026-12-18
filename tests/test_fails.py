import unittest

import shop.cart


class FailsTest(unittest.TestCase):
    def test_has_cart_total(self):
        self.assertTrue(hasattr(shop.cart, "cart_total"))


if __name__ == "__main__":
    unittest.main()
