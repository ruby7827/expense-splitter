import unittest
from src.balance import calculate_balances, settle_debts


class TestBalance(unittest.TestCase):
    def test_one_person_pays_for_three(self):
        data = {
            "people": ["Rübabə", "Gülay", "Hilalə"],
            "expenses": [{"payer": "Hilalə", "amount": 90.0}],
        }
        balances = calculate_balances(data)
        self.assertEqual(balances["Hilalə"], 60.0)
        self.assertEqual(balances["Rübabə"], -30.0)
        self.assertEqual(balances["Gülay"], -30.0)

        debts = settle_debts(balances)
        self.assertEqual(
            debts,
            [
                {"from": "Rübabə", "to": "Hilalə", "amount": 30.0},
                {"from": "Gülay", "to": "Hilalə", "amount": 30.0},
            ],
        )

    def test_no_expenses(self):
        data = {
            "people": ["Rübabə", "Gülay", "Hilalə"],
            "expenses": [],
        }
        self.assertEqual(
            calculate_balances(data),
            {"Rübabə": 0.0, "Gülay": 0.0, "Hilalə": 0.0},
        )
        self.assertEqual(settle_debts(calculate_balances(data)), [])

    def test_multiple_payers_ali_vusal_leyla(self):
        data = {
            "people": ["Ali", "Vüsal", "Leyla"],
            "expenses": [
                {"payer": "Ali", "amount": 60.0},
                {"payer": "Vüsal", "amount": 30.0},
            ],
        }
        balances = calculate_balances(data)
        self.assertEqual(balances, {"Ali": 30.0, "Vüsal": 0.0, "Leyla": -30.0})

        debts = settle_debts(balances)
        self.assertEqual(debts, [{"from": "Leyla", "to": "Ali", "amount": 30.0}])

    def test_rounding_100_split_three_ways(self):
        data = {
            "people": ["Ali", "Vüsal", "Leyla"],
            "expenses": [{"payer": "Ali", "amount": 100.0}],
        }
        balances = calculate_balances(data)
        self.assertEqual(balances["Ali"], 66.67)
        self.assertEqual(balances["Vüsal"], -33.33)
        self.assertEqual(balances["Leyla"], -33.33)

        debts = settle_debts(balances)
        self.assertEqual(
            debts,
            [
                {"from": "Vüsal", "to": "Ali", "amount": 33.33},
                {"from": "Leyla", "to": "Ali", "amount": 33.33},
            ],
        )

    def test_balances_sum_to_zero_across_scenarios(self):
        scenarios = [
            {
                "people": ["Ali", "Vüsal", "Leyla"],
                "expenses": [
                    {"description": "Hotel", "amount": 90.0, "payer": "Ali"},
                    {"description": "Food", "amount": 30.0, "payer": "Vüsal"},
                ],
            },
            {
                "people": ["Ali", "Vüsal", "Leyla"],
                "expenses": [
                    {"description": "Taxi", "amount": 100.0, "payer": "Ali"},
                ],
            },
            {
                "people": ["A", "B", "C", "D"],
                "expenses": [
                    {"description": "Tickets", "amount": 75.5, "payer": "B"},
                    {"description": "Dinner", "amount": 44.25, "payer": "D"},
                ],
            },
        ]
        for data in scenarios:
            balances = calculate_balances(data)
            self.assertAlmostEqual(sum(balances.values()), 0.0, places=1)

    def test_single_person_group_balance_zero(self):
        data = {
            "people": ["Ali"],
            "expenses": [
                {"description": "Coffee", "amount": 15.0, "payer": "Ali"},
            ],
        }
        self.assertEqual(calculate_balances(data), {"Ali": 0.0})

    def test_settlements_sum_equals_positive_balances(self):
        data = {
            "people": ["Ali", "Vüsal", "Leyla"],
            "expenses": [
                {"description": "Hotel", "amount": 90.0, "payer": "Ali"},
                {"description": "Food", "amount": 30.0, "payer": "Vüsal"},
            ],
        }
        balances = calculate_balances(data)
        positive_sum = sum(b for b in balances.values() if b > 0)
        settlements = settle_debts(balances)
        payments_sum = sum(item["amount"] for item in settlements)
        self.assertAlmostEqual(payments_sum, positive_sum, places=2)

    def test_empty_group_returns_empty_result(self):
        data = {"people": [], "expenses": []}
        balances = calculate_balances(data)
        self.assertEqual(balances, {})
        self.assertEqual(settle_debts(balances), [])


if __name__ == "__main__":
    unittest.main()