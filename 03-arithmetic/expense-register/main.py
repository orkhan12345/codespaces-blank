def total(expenses):
    return sum(expenses)

def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return [int(line.strip()) for line in file if line.strip()]
    except FileNotFoundError:
        return []

def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(str(amount) + "\n")

expenses = load("expenses.txt")

while True:
    choice = input("1 add, 2 total, 0 exit: ")

    if choice == "1":
        cents = int(input("Cents: "))
        expenses.append(cents)
        save("expenses.txt", expenses)

    elif choice == "2":
        print(total(expenses))

    elif choice == "0":
        break