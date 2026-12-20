"""Rules for removing people and expenses (used by the website)."""


def remove_person(data, name):
    """Remove a person from the group.
    Raise ValueError if the person is not in the group or has paid an expense."""
    if name not in data["people"]:
        raise ValueError(f"'{name}' is not in the group.")
    if any(expense["payer"] == name for expense in data["expenses"]):
        raise ValueError(f"'{name}' paid for an expense. Delete that expense first.")
    data["people"].remove(name)


def remove_expense(data, index):
    """Delete the expense at this position (0 is the first one).
    Raise ValueError if there is no such expense."""
    if not 0 <= index < len(data["expenses"]):
        raise ValueError("Expense not found.")
    del data["expenses"][index]
