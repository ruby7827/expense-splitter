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
        self.assertEqual(len(debts), 2)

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


if __name__ == "__main__":
    unittest.main()