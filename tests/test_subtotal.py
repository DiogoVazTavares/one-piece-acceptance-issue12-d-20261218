import unittest
from ledger import subtotal


class SubtotalTests(unittest.TestCase):
    def test_subtotal_empty(self):
        self.assertEqual(subtotal([]), 0)

    def test_subtotal_ignores_discounts(self):
        order = [dict(price_cents=1000, quantity=2, discount_cents=100),
                 dict(price_cents=500, quantity=1, discount_cents=0)]
        self.assertEqual(subtotal(order), 2500)
