import unittest

from src.removal import remove_expense, remove_person


def sample_data():
    return {
        "people": ["Ali", "Vüsal", "Leyla"],
        "expenses": [
            {"description": "Hotel", "amount": 90.0, "payer": "Ali"},
            {"description": "Food", "amount": 30.0, "payer": "Vüsal"},
        ],
    }


class TestRemoval(unittest.TestCase):
    def test_remove_person_who_paid_nothing(self):
        data = sample_data()
        remove_person(data, "Leyla")
        self.assertEqual(data["people"], ["Ali", "Vüsal"])

    def test_cannot_remove_person_who_paid(self):
        with self.assertRaises(ValueError):
            remove_person(sample_data(), "Ali")

    def test_cannot_remove_unknown_person(self):
        with self.assertRaises(ValueError):
            remove_person(sample_data(), "Nigar")

    def test_remove_expense(self):
        data = sample_data()
        remove_expense(data, 0)
        self.assertEqual([e["description"] for e in data["expenses"]], ["Food"])

    def test_remove_expense_with_bad_index(self):
        for index in (-1, 2):
            with self.assertRaises(ValueError):
                remove_expense(sample_data(), index)


if __name__ == "__main__":
    unittest.main()
