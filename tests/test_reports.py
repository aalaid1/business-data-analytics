import unittest
from analytics import summarize

ROW = dict(product="A", quantity="2", price="1.10", unit_cost="0.55", category="Paper")


class Reports(unittest.TestCase):
    def test_series(self):
        report = summarize([dict(ROW, date="2025-02-01"), dict(ROW, date="2024-11-01")])
        self.assertEqual(list(report["monthly_sales"]), ["2024-11", "2025-02"])
        self.assertEqual(report["category_sales"], {"Paper": "4.40"})
        self.assertEqual(report["margin_percent"], "50.00")

    def test_invalid(self):
        for change in [dict(price="NaN"), dict(date="2025-02-29"), dict(product=" "),
                       dict(quantity="1.2"), dict(price="2.555"), dict(unit_cost=None)]:
            with self.assertRaisesRegex(ValueError, "record 2"):
                summarize([dict(ROW, **change)])

    def test_zero(self):
        self.assertIsNone(summarize([dict(ROW, quantity="0")])["margin_percent"])
