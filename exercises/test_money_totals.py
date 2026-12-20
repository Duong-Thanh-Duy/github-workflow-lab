from decimal import Decimal, localcontext
import unittest

from exercises.money_totals import total_amount


class MoneyTests(unittest.TestCase):
    def test_decimal_exactness_and_round_once(self):
        self.assertEqual(total_amount(["0.1", "0.2"]), Decimal("0.30"))
        self.assertEqual(total_amount(["0.005", "0.005"]), Decimal("0.01"))

    def test_refunds_zero_places_and_empty(self):
        self.assertEqual(total_amount(["10.5", "-2.5"], places=0), Decimal("8"))
        self.assertEqual(total_amount(["-0.005"]), Decimal("-0.01"))
        self.assertEqual(str(total_amount([])), "0.00")

    def test_caller_decimal_context_does_not_change_result(self):
        with localcontext() as context:
            context.prec = 3
            self.assertEqual(total_amount(["1234.56", "0.01"]), Decimal("1234.57"))
            with self.assertRaises(ValueError):
                total_amount(["1000000000001"])

    def test_invalid_amounts_and_precision(self):
        for amount in [0.1, True, None, "NaN", "Infinity", "no", "1e13", "0.0000001"]:
            with self.subTest(amount=amount), self.assertRaises(ValueError):
                total_amount([amount])
        for places in [-1, 7, True, 1.5]:
            with self.subTest(places=places), self.assertRaises(ValueError):
                total_amount([], places)


if __name__ == "__main__":
    unittest.main()
