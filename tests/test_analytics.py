import unittest
from analytics import summarize

class AnalyticsTests(unittest.TestCase):
    def test_profit(self):
        self.assertEqual(summarize([dict(product='A',quantity='2',price='10.50',unit_cost='4')])['gross_profit'],'13.00')
    def test_empty(self):
        self.assertEqual(summarize([])['revenue'],'0')
    def test_negative(self):
        with self.assertRaises(ValueError):
            summarize([dict(product='A',quantity='-1',price='10',unit_cost='4')])
