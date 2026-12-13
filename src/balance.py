def calculate_balances(data):
    """Hər adamın xalis balansını hesablayır: müsbət = ona pul çatmalıdır, mənfi = o borcludur."""
    people = data.get("people", [])
    expenses = data.get("expenses", [])

    # Əvvəlcə hər kəsin balansını 0.0 edirik
    balances = {person: 0.0 for person in people}
    if not people:
        return balances

    for expense in expenses:
        amount = float(expense["amount"])
        # Aşağıdakı açar adlarını group.py-dəki adla eyniləşdir (məsələn: "payer" və ya "paid_by")
        payer = expense.get("payer") or expense.get("paid_by")
        share = amount / len(people)

        # Ödəyən adamın balansına ümumi məbləğ əlavə olunur
        if payer in balances:
            balances[payer] += amount

        # Hər kəsin payına düşən məbləğ balansından çıxılır
        for person in people:
            balances[person] -= share

    # Kəsrləri 2 rəqəmə yuvarlaqlaşdırırıq
    return {person: round(bal, 2) for person, bal in balances.items()}


def settle_debts(balances):
    """Balanslara əsasən kimin kimə nə qədər pul verməli olduğunu hesablayır."""
    debtors = []    # Borclular: [ad, borc_məbləği]
    creditors = []  # Alacaqlılar: [ad, alacaq_məbləği]

    for person, bal in balances.items():
        if bal < -0.01:
            debtors.append([person, round(-bal, 2)])
        elif bal > 0.01:
            creditors.append([person, round(bal, 2)])

    settlements = []
    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):
        debtor_name, debt_amount = debtors[i]
        creditor_name, creditor_amount = creditors[j]

        pay_amount = round(min(debt_amount, creditor_amount), 2)
        settlements.append({
            "from": debtor_name,
            "to": creditor_name,
            "amount": pay_amount,
        })

        debtors[i][1] = round(debt_amount - pay_amount, 2)
        creditors[j][1] = round(creditor_amount - pay_amount, 2)

        if debtors[i][1] <= 0.01:
            i += 1
        if creditors[j][1] <= 0.01:
            j += 1

    return settlements