"""Rules for changing the group: people and expenses."""


def add_person(data, name):
    """Add a person to data["people"].
    Raise ValueError if the name is empty or already exists."""
    raise NotImplementedError


def add_expense(data, description, amount, payer):
    """Add an expense to data["expenses"].
    Raise ValueError if: amount <= 0, payer is not in the group,
    or the group has fewer than 2 people."""
    raise NotImplementedError
