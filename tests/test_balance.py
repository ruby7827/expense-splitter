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
        0 - 30 == -30.0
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


if __name__ == "__main__":
    unittest.main()