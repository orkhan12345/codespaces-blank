# Expense Register

## Project Overview

This Python application allows users to record expenses,
calculate total spending and store data between sessions.

## Requirements

- Python 3
- Terminal or GitHub Codespaces
- No external libraries required

## Run

From the repository root, execute:

```bash
cd 19-final-project
python3 main.py
```

## Menu

- 1: Add an expense
- 2: Display total expenses
- 0: Exit the application

Unknown options and invalid amounts display an error message
without terminating the menu.

## Data Format

Expenses are stored as positive integer cents in expenses.txt.
Each line contains one amount using UTF-8 encoding.
Data is loaded at startup and saved after each valid addition.

Private expense files are excluded through .gitignore.

## Tests

Run the automated tests:

```bash
python3 test_main.py
```

Expected output: OK

| Test case | Expected result |
|---|---|
| Add 100 and 250 | 350 |
| Empty expense list | 0 |
| Invalid text: abc | Rejected |
| Zero amount | Rejected |
| Negative amount | Rejected |
| Unknown menu option | Menu continues |
| Restart application | Saved data restored |
| Missing data file | Empty expense list |

## Limitations

- The application uses a command-line interface.
- Expenses do not include categories or dates.
- Editing and deleting expenses are not supported.
- Data is stored locally in a text file.
- File saving is not atomic.
- Multiple users are not supported.

## Project History

| Increment | Description |
|---|---|
| P01 | Requirements and project plan |
| P02 | Functions, a list and a menu |
| P03 | Persistent data |
| P04 | Validation and error handling |
| P05 | The integrated project and tests |
| P06 | README and handing in the project |

## Repository

https://github.com/orkhan12345/codespaces-blank