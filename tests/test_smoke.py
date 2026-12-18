import unittest

import shop.cart


class SmokeTest(unittest.TestCase):
    def test_module_imports(self):
        self.assertTrue(shop.cart.__doc__)


if __name__ == "__main__":
    unittest.main()
