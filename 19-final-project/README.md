# Expense Register

## Project Goal
Create a Python application for recording expenses,
calculating totals, and saving data between sessions.

## Acceptance Criteria
- Expenses must be positive integers in cents.
- Adding 100 and 250 cents must give a total of 350.
- The menu must repeat until the user selects Exit.
- Invalid options must not terminate the program.
- Zero, negative and invalid amounts must be rejected.
- Saved expenses must remain available after restarting.
- Test data must be separate from personal expense data.

## Project Plan

| Increment | Task | Expected Result |
|---|---|---|
| P01 | Requirements and planning | Published README |
| P02 | Menu and expense register | Working menu |
| P03 | File persistence | Data saved and loaded |
| P04 | Input validation | Invalid inputs rejected |
| P05 | Integration and testing | Passing tests |
| P06 | Documentation and handover | Completed application |

## Test Cases
- Add 100 and 250: total is 350.
- Add 0 or -50: input is rejected.
- Enter letters: error message is displayed.
- Select an unknown option: menu continues.
- Restart the program: saved expenses are restored.
- Select 0: program exits.