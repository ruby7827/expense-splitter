"""Console menu. Connects storage, group and calculator."""
from src import balance, group, storage

MENU = """
=== Expense Splitter ===
1. Add person
2. Show people
3. Add expense
4. Show expenses
5. Who owes whom
0. Exit
"""


def handle_add_person(data):
    name = input("Name: ")
    group.add_person(data, name)
    storage.save_data(data)
    print(f"{name.strip()} added.")


def handle_show_people(data):
    if not data["people"]:
        print("No people yet.")
        return
    for number, name in enumerate(data["people"], start=1):
        print(f"{number}. {name}")


def read_amount():
    """Ask for an amount and return it as a float. Accepts 12.5 and 12,5."""
    text = input("Amount (AZN): ").strip().replace(",", ".")
    try:
        return float(text)
    except ValueError:
        raise ValueError("Amount must be a number.")


def handle_add_expense(data):
    description = input("Description: ").strip()
    amount = read_amount()
    handle_show_people(data)
    payer = input("Who paid (name): ").strip()
    group.add_expense(data, description, amount, payer)
    storage.save_data(data)
    print("Expense added.")


def handle_show_expenses(data):
    if not data["expenses"]:
        print("No expenses yet.")
        return
    for number, expense in enumerate(data["expenses"], start=1):
        print(
            f"{number}. {expense['description']} - "
            f"{expense['amount']:.2f} AZN (paid by {expense['payer']})"
        )


def handle_settlements(data):
    balances = balance.calculate_balances(data)
    settlements = balance.settle_debts(balances)
    if not settlements:
        print("Nobody owes anything.")
        return
    for payment in settlements:
        print(f"{payment['from']} pays {payment['to']}: {payment['amount']:.2f} AZN")


ACTIONS = {
    "1": handle_add_person,
    "2": handle_show_people,
    "3": handle_add_expense,
    "4": handle_show_expenses,
    "5": handle_settlements,
}


def main():
    """Show the menu in a loop until the user chooses to exit."""
    try:
        data = storage.load_data()
    except ValueError as error:
        print(f"Could not load data: {error}")
        return

    while True:
        print(MENU)
        choice = input("Choose: ").strip()
        if choice == "0":
            print("Goodbye!")
            break
        action = ACTIONS.get(choice)
        if action is None:
            print("Invalid choice. Please enter 0-5.")
            continue
        try:
            action(data)
        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()