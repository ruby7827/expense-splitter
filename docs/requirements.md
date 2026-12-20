# Expense Splitter: Business Requirements Document

**Course:** Programming Technologies
**Team:** Ruby (Rübabə Qubadova) + 2 teammates
**Version:** 1.0

## 1. Introduction

### 1.1 Purpose
Friends who travel or live together often pay for shared costs one by one. At the end nobody knows exactly who owes whom. Expense Splitter records the shared expenses of a group and calculates how much each person owes, so the group can settle up with as few payments as possible.

### 1.2 Target users
A small group of friends (for example 3-10 people) sharing costs on a trip.

### 1.3 Scope
**In scope:**
- Managing the people in a group
- Recording expenses (who paid, how much)
- Splitting each expense equally between all group members
- Showing who owes money to whom
- Saving data locally in a JSON file

**Out of scope:** login, server, cloud, deployment, unequal splits, multiple currencies.

### 1.4 Technology
Python, with both a console application and a Flask web interface (`http://127.0.0.1:5000`), sharing persistent storage in `data.json`.

## 2. Functional Requirements

| ID | Requirement |
|----|-------------|
| FR1 | The system shall allow the user to add a person to the group by name. |
| FR2 | The system shall reject an empty name and a name that already exists in the group. |
| FR3 | The system shall display the list of all people in the group. |
| FR4 | The system shall allow the user to add an expense with a description, an amount and the person who paid. |
| FR5 | The system shall reject an expense if the amount is not greater than 0 or if the payer is not in the group. |
| FR6 | The system shall split each expense equally between all people in the group (including the payer). |
| FR7 | The system shall calculate the balance of each person (total paid minus total share). |
| FR8 | The system shall show who owes money to whom, as a list of payments ("A pays B: X AZN"). |
| FR9 | The system shall display the list of all recorded expenses. |
| FR10 | The system shall save all data to a JSON file and load it when the program starts. |
| FR11 | The application shall provide a Flask web interface at `http://127.0.0.1:5000` sharing `data.json` with the console app. |
| FR12 | The web page shall display 4 statistics cards: Total spent, Expenses (count), People (count), and Each share. |
| FR13 | The web interface shall validate adding people (rejecting empty/duplicate names in a red top box) and expenses (rejecting non-numeric, `<= 0` amounts, unknown payers, or `< 2` people). |
| FR14 | The web interface shall show balance chips, "Who owes whom" payments (or no-debt message), a "Who paid what" bar chart, and a "Copy summary" button. |
| FR15 | Each expense shall have an `x` delete button; each person shall have an `x` remove button, blocking removal if they paid for an expense until deleted. |
| FR16 | The web interface shall provide a "Start over" action that clears all people and expenses after confirmation. |

## 3. Non-Functional Requirements

- **NFR1 Accuracy:** money calculations must be exact to 2 decimal places. The sum of all shares of an expense must equal the expense amount.
- **NFR2 Usability:** the console menu must be simple and show clear error messages for invalid input.
- **NFR3 Maintainability:** the code is split into modules (models, storage, calculator, interface) and the calculation logic is covered by unit tests.

## 4. User Stories and Acceptance Criteria

### US1: Add people to the group (FR1, FR2, FR3)
**As a** traveller, **I want to** add my friends to the group, **so that** we can share expenses with them.

**Acceptance criteria:**
1. Given a valid unique name, when I add it, then the person appears in the group list.
2. Given an empty name, when I add it, then the system shows an error and does not add anyone.
3. Given a name that already exists, when I add it, then the system shows an error and does not add a duplicate.

### US2: Add an expense (FR4, FR5)
**As a** traveller, **I want to** record an expense and who paid for it, **so that** everyone's payments are tracked.

**Acceptance criteria:**
1. Given a description, an amount greater than 0 and a payer who is in the group, when I add the expense, then it is saved and appears in the expense list.
2. Given an amount of 0, a negative amount or a non-number, then the system shows an error and does not save the expense.
3. Given a payer who is not in the group, then the system shows an error and does not save the expense.
4. Given a group with fewer than 2 people, then the system does not allow adding an expense.

### US3: Split the cost equally (FR6)
**As a** traveller, **I want** every expense to be split equally between all group members, **so that** I do not have to calculate shares manually.

**Acceptance criteria:**
1. Given an expense of 90 AZN in a group of 3, then each person's share is 30 AZN.
2. Given an amount that cannot be divided exactly (for example 100 AZN between 3), then shares are rounded to 2 decimals and the shares add up to exactly 100 AZN.

### US4: See who owes whom (FR7, FR8)
**As a** traveller, **I want to** see who owes money to whom, **so that** we know how to settle up.

**Acceptance criteria:**
1. Given Ali paid 90 AZN in a group of Ali, Vüsal and Leyla, then the result is "Vüsal pays Ali: 30.00 AZN" and "Leyla pays Ali: 30.00 AZN".
2. Given several expenses paid by different people, then the result takes all expenses into account and total money paid equals total money received.
3. Given everyone is already even, then the system shows "Nobody owes anything".
4. A person with a balance of 0 does not appear in the payment list.

### US5: View the expense history (FR9)
**As a** traveller, **I want to** see all recorded expenses, **so that** I can check that nothing is missing or wrong.

**Acceptance criteria:**
1. Given recorded expenses, then each one is shown with its description, amount and payer.
2. Given no expenses, then the system shows "No expenses yet".

### US6: Keep my data between sessions (FR10)
**As a** traveller, **I want** my group and expenses to be saved, **so that** I do not lose them when I close the program.

**Acceptance criteria:**
1. Given I added people and expenses and closed the program, when I open it again, then all data is still there.
2. Given the data file does not exist (first launch), then the program starts with an empty group without crashing.
3. Given the data file is damaged, then the program shows an error message and does not crash.

### US7: View web summary and balances (FR11, FR12, FR14)
**As a** traveller, **I want to** view the group summary and balances on a web page, **so that** everyone can check costs easily in a browser.

**Acceptance criteria:**
1. Given the Flask app is running and `data.json` has data, when I open `http://127.0.0.1:5000`, then the page shows the same people and expenses as the console app.
2. Given expenses exist, when the page loads, then the 4 stats cards show Total spent, Expenses count, People count, and Each share.
3. Given balances are calculated, when rendered, then balance chips show gets back/owes/even and the "Who paid what" bar chart reflects each person's payments.
4. Given no debts remain, when rendered, then "Who owes whom" states that nobody owes anything.

### US8: Add people and expenses in the web form (FR13)
**As a** traveller, **I want to** add people and expenses with clear validation, **so that** typos do not corrupt the split.

**Acceptance criteria:**
1. Given an empty or duplicate name, when submitted, then the form rejects it and shows a red error box at the top.
2. Given a non-numeric, `0`, or negative amount, when submitted, then the expense is rejected with an error message.
3. Given fewer than 2 people or an unknown payer, when submitted, then the expense is rejected with an error message.
4. Given valid inputs, when submitted, then the expense is saved to `data.json` and appears in the list.

### US9: Copy summary, delete expenses, and remove people safely (FR14, FR15)
**As a** traveller, **I want to** copy the summary and delete items safely, **so that** I can share results and fix mistakes.

**Acceptance criteria:**
1. Given payments exist, when I click "Copy summary", then the total and "Who owes whom" payments are copied as text.
2. Given an expense is listed, when I click its `x` button, then it is deleted and totals/balances update.
3. Given a person has no expenses paid, when I click their `x` button, then they are removed from the group.
4. Given a person paid for an expense, when I try to remove them, then removal is blocked with an error asking to delete that expense first.

### US10: Start over after a trip (FR16)
**As a** traveller, **I want to** start over for a new group, **so that** I can clear old data safely.

**Acceptance criteria:**
1. Given I click "Start over", when prompted, then a confirmation question appears before deleting anything.
2. Given I cancel the confirmation, when dismissed, then people and expenses remain unchanged.
3. Given I confirm "Start over", when accepted, then all people and expenses are deleted and `data.json` is updated.

## 5. Example Scenario

Ali, Vüsal and Leyla go on a trip.
- Ali pays 90 AZN for the hotel. Share per person: 30. Ali balance: +60.
- Vüsal pays 30 AZN for food.

Total spent: 120 AZN, share per person: 40 AZN.

| Person | Paid | Share | Balance |
|--------|------|-------|---------|
| Ali | 90 | 40 | +50 |
| Vüsal | 30 | 40 | -10 |
| Leyla | 0 | 40 | -40 |

Result: Vüsal pays Ali 10.00 AZN, Leyla pays Ali 40.00 AZN.
