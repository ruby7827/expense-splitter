import unittest

from src.calculator import calculate_balances, calculate_settlements


class TestCalculator(unittest.TestCase):
    def setUp(self):
        # Example scenario from docs/requirements.md
        self.people = ["Ali", "Vüsal", "Leyla"]
        self.expenses = [
            {"description": "Hotel", "amount": 90.0, "payer": "Ali"},
            {"description": "Food", "amount": 30.0, "payer": "Vüsal"},
        ]

    def test_balances(self):
        balances = calculate_balances(self.people, self.expenses)
        self.assertAlmostEqual(balances["Ali"], 50.0)
        self.assertAlmostEqual(balances["Vüsal"], -10.0)
        self.assertAlmostEqual(balances["Leyla"], -40.0)

    def test_settlements(self):
        balances = {"Ali": 50.0, "Vüsal": -10.0, "Leyla": -40.0}
        result = sorted(calculate_settlements(balances))
        self.assertEqual(result, [("Leyla", "Ali", 40.0), ("Vüsal", "Ali", 10.0)])

    def test_nobody_owes_anything(self):
        self.assertEqual(calculate_settlements({"Ali": 0.0, "Vüsal": 0.0}), [])


if __name__ == "__main__":
    unittest.main()
