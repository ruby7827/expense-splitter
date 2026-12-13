import json


def load_data(path="data.json"):
    try:
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"people": [], "expenses": []}
    except json.JSONDecodeError:
        raise ValueError("Data file is damaged and cannot be read.")


def save_data(data, path="data.json"):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)