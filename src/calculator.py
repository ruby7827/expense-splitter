"""Money calculations: balances and who pays whom."""


def calculate_balances(people, expenses):
    """Return {name: balance}. balance = total paid - total share.
    Every expense is split equally between all people (payer included).
    Positive balance = others owe this person. Negative = this person owes."""
    raise NotImplementedError


def calculate_settlements(balances):
    """Return a list of (debtor, creditor, amount) tuples, amount rounded to 2 decimals.
    People with balance 0 do not appear."""
    raise NotImplementedError
