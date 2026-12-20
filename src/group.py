def add_person(data, name):
    clean_name = name.strip()
    if not clean_name:
        raise ValueError("Name cannot be empty.")
    existing_names = [person.lower() for person in data["people"]]
    if clean_name.lower() in existing_names:
        raise ValueError(f"'{clean_name}' is already in the group.")
    data["people"].append(clean_name)


def add_expense(data, description, amount, payer):
    if len(data["people"]) < 2:
        raise ValueError("At least 2 people are required to split an expense.")
    if payer not in data["people"]:
        raise ValueError(f"Payer '{payer}' is not in the group.")
    if amount <= 0:
        raise ValueError("Expense amount must be greater than 0.")

    data["expenses"].append({
        "description": description.strip(),
        "amount": float(amount),
        "payer": payer
    })