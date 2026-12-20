import os
import tempfile
import unittest
from src.storage import load_data, save_data
from src.group import add_person, add_expense


class TestStorageAndGroup(unittest.TestCase):
    def test_load_missing_file_returns_empty(self):
        data = load_data("non_existent_file_123.json")
        self.assertEqual(data, {"people": [], "expenses": []})

    def test_save_and_load_data(self):
        with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tmp:
            temp_path = tmp.name
        try:
            sample = {"people": ["Ali", "Vüsal"], "expenses": []}
            save_data(sample, temp_path)
            loaded = load_data(temp_path)
            self.assertEqual(loaded, sample)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_load_damaged_file_raises_value_error(self):
        with tempfile.NamedTemporaryFile("w", delete=False, suffix=".json", encoding="utf-8") as tmp:
            tmp.write("{bad json")
            temp_path = tmp.name
        try:
            with self.assertRaises(ValueError):
                load_data(temp_path)
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)

    def test_add_person_valid_and_errors(self):
        data = {"people": [], "expenses": []}
        add_person(data, "  Ali  ")
        self.assertEqual(data["people"], ["Ali"])

        with self.assertRaises(ValueError):
            add_person(data, "   ")
        with self.assertRaises(ValueError):
            add_person(data, "Ali")

    def test_add_person_case_insensitive(self):
        data = {"people": [], "expenses": []}
        add_person(data, "Ali")

       
        with self.assertRaises(ValueError):
            add_person(data, "ali")
        with self.assertRaises(ValueError):
            add_person(data, "ALI")

    
        self.assertEqual(data["people"], ["Ali"])

       
        add_person(data, "Vali")
        self.assertEqual(data["people"], ["Ali", "Vali"])

    def test_add_expense_valid_and_errors(self):
        data = {"people": ["Ali"], "expenses": []}
        with self.assertRaises(ValueError):
            add_expense(data, "Hotel", 90, "Ali")

        add_person(data, "Vüsal")
        with self.assertRaises(ValueError):
            add_expense(data, "Hotel", 90, "Leyla")
        with self.assertRaises(ValueError):
            add_expense(data, "Hotel", 0, "Ali")

        add_expense(data, "Hotel", 90, "Ali")
        self.assertEqual(len(data["expenses"]), 1)
        self.assertEqual(data["expenses"][0]["amount"], 90.0)


if __name__ == "__main__":
    unittest.main()
    