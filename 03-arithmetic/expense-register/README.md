# Expense Register

## Purpose of the program

Expense Register is a Python application that allows
users to record expenses, calculate their total spending
and store expense data for future use.

## Requirements and acceptance criteria

- Add expenses in cents.
- Calculate and display total expenses.
- Save expenses automatically to a text file.
- Load saved expenses when the program restarts.
- Reject zero, negative and non-numeric amounts.
- Handle unknown menu options.
- Handle damaged data files without overwriting them.
- Keep private expense data out of GitHub.

## Increment plan

1. Create the project structure and README.
2. Implement the basic menu and total function.
3. Implement persistent data storage.
4. Add input validation and error handling.
5. Integrate the program and automated tests.
6. Complete documentation and publish the final version.

## How to run

Open the expense-register folder in the terminal.

Run the application:

    python3 main.py

Menu options:

- 1: Add an expense.
- 2: Display total expenses.
- 0: Exit the program.

## Tests

Run the automated tests:

    python3 test_main.py

Expected result: OK

Test cases:

| Test case | Expected result |
|---|---|
| Amount abc | Invalid amount |
| Amount 0 | Invalid amount |
| Amount -5 | Invalid amount |
| Amount 250 | Accepted |
| Total of 100 and 250 | 350 |
| Empty expense list | 0 |
| Save and load expenses | Same values |
| Unknown menu option | Unknown option |
| Restart application | Saved data retained |

## Project files

- main.py - Main application.
- test_main.py - Automated tests.
- README.md - Project documentation.
- .gitignore - Excludes private and temporary data.

## Technologies used

- Python 3
- Git and GitHub
- GitHub Codespaces
- Visual Studio Code
- Markdown