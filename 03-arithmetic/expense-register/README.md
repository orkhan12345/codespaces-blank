# Expense Register

## Purpose of the program

The purpose of this program is to help users record,
organize and monitor their daily expenses.

## Requirements and acceptance criteria

- The user can add a new expense.
- Each expense has a name, category and amount.
- The program displays all recorded expenses.
- The program calculates the total amount spent.
- Negative amounts and invalid inputs are rejected.
- Expenses are saved to a file and loaded when restarted.

## Increment plan

1. Create a basic menu and program structure.
2. Implement the function for adding expenses.
3. Display expenses and calculate the total.
4. Add input validation and error handling.
5. Implement saving and loading expenses.
6. Write tests and verify the final program.

## How to run

Open the project folder in Codespaces and run:

python3 main.py

## Tests

- Add an expense of 20 and verify the total is 20.
- Add expenses of 20 and 30 and verify the total is 50.
- Check that negative amounts are rejected.
- Check that invalid text input is handled correctly.
- Check that an empty expense register has a total of 0.
- Restart the program and verify that saved expenses
  are loaded correctly.