"""Saving and loading the group's data (JSON file).

Data format:
{"people": ["Ali", "Vüsal"],
 "expenses": [{"description": "Hotel", "amount": 90.0, "payer": "Ali"}]}
"""

DEFAULT_PATH = "data.json"


def load_data(path=DEFAULT_PATH):
    """Return the data dict from the file. If the file does not exist,
    return {"people": [], "expenses": []}. Raise ValueError if the file is damaged."""
    raise NotImplementedError


def save_data(data, path=DEFAULT_PATH):
    """Write the data dict to the file as JSON."""
    raise NotImplementedError
