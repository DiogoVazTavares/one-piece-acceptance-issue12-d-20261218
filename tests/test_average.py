import unittest
from ledger import average_unit_price


class AverageUnitPriceTests(unittest.TestCase):
    def test_average_unit_price_empty(self):
        self.assertEqual(average_unit_price([]), 0)

    def test_average_unit_price_rounds_down(self):
        order = [dict(price_cents=1000, quantity=2, discount_cents=0),
                 dict(price_cents=500, quantity=1, discount_cents=0)]
        self.assertEqual(average_unit_price(order), 833)
