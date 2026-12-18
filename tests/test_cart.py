import unittest

from shop.cart import cart_total


class CartTotalTest(unittest.TestCase):
    def test_empty_cart_is_zero(self):
        self.assertEqual(cart_total([]), 0)

    def test_sums_lines(self):
        self.assertEqual(cart_total([{"price": 2.5, "qty": 2}, {"price": 1, "qty": 1}]), 6)


if __name__ == "__main__":
    unittest.main()
