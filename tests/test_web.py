import os
import tempfile
import unittest

try:
    from src import web
except ImportError:  # Flask is not installed
    web = None


@unittest.skipIf(web is None, "Flask is not installed (pip install flask)")
class TestWebApi(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.old_path = web.DATA_PATH
        web.DATA_PATH = os.path.join(self.tmp.name, "data.json")
        self.client = web.app.test_client()

    def tearDown(self):
        web.DATA_PATH = self.old_path
        self.tmp.cleanup()

    def add_person(self, name):
        return self.client.post("/api/people", json={"name": name})

    def add_expense(self, description, amount, payer):
        return self.client.post(
            "/api/expenses",
            json={"description": description, "amount": amount, "payer": payer},
        )

    def test_empty_state(self):
        state = self.client.get("/api/state").get_json()
        self.assertEqual(state["people"], [])
        self.assertEqual(state["settlements"], [])

    def test_add_person_and_reject_duplicate_and_empty(self):
        self.assertEqual(self.add_person("Ali").status_code, 200)
        self.assertEqual(self.add_person("Ali").status_code, 400)
        self.assertEqual(self.add_person("   ").status_code, 400)

    def test_example_scenario(self):
        for name in ["Ali", "Vüsal", "Leyla"]:
            self.add_person(name)
        self.add_expense("Hotel", "90", "Ali")
        response = self.add_expense("Food", "30", "Vüsal")
        state = response.get_json()
        self.assertEqual(
            state["settlements"],
            [
                {"from": "Vüsal", "to": "Ali", "amount": 10.0},
                {"from": "Leyla", "to": "Ali", "amount": 40.0},
            ],
        )

    def test_invalid_amount_is_rejected(self):
        self.add_person("Ali")
        self.add_person("Vüsal")
        self.assertEqual(self.add_expense("X", "abc", "Ali").status_code, 400)
        self.assertEqual(self.add_expense("X", "-5", "Ali").status_code, 400)
        self.assertEqual(self.add_expense("X", "nan", "Ali").status_code, 400)

    def test_payer_must_be_in_group(self):
        self.add_person("Ali")
        self.add_person("Vüsal")
        self.assertEqual(self.add_expense("X", "10", "Leyla").status_code, 400)

    def test_stats(self):
        for name in ["Ali", "Vüsal", "Leyla"]:
            self.add_person(name)
        self.add_expense("Hotel", "90", "Ali")
        stats = self.add_expense("Food", "30", "Vüsal").get_json()["stats"]
        self.assertEqual(stats["total"], 120.0)
        self.assertEqual(stats["per_person"], 40.0)
        self.assertEqual(stats["count"], 2)
        self.assertEqual(stats["paid"], {"Ali": 90.0, "Vüsal": 30.0, "Leyla": 0.0})

    def test_delete_expense(self):
        self.add_person("Ali")
        self.add_person("Vüsal")
        self.add_expense("Hotel", "90", "Ali")
        state = self.client.delete("/api/expenses/0").get_json()
        self.assertEqual(state["expenses"], [])
        self.assertEqual(self.client.delete("/api/expenses/5").status_code, 400)

    def test_remove_person(self):
        self.add_person("Ali")
        self.add_person("Vüsal")
        response = self.client.post("/api/people/remove", json={"name": "Vüsal"})
        self.assertEqual(response.get_json()["people"], ["Ali"])
        response = self.client.post("/api/people/remove", json={"name": "Nigar"})
        self.assertEqual(response.status_code, 400)

    def test_reset(self):
        self.add_person("Ali")
        state = self.client.post("/api/reset").get_json()
        self.assertEqual(state["people"], [])

    def test_page_is_served(self):
        self.assertEqual(self.client.get("/").status_code, 200)


if __name__ == "__main__":
    unittest.main()
