def total(expenses):
    return sum(expenses)


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for amount in expenses:
            file.write(f"{amount}\n")


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return [int(line) for line in file if line.strip()]
    except FileNotFoundError:
        return []


def main():
    expenses = load("expenses.txt")

    while True:
        print("1 - Add expense")
        print("2 - Show total")
        print("0 - Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = int(input("Enter amount in cents: "))
            expenses.append(amount)
            save("expenses.txt", expenses)

        elif choice == "2":
            print(total(expenses))

        elif choice == "0":
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main()