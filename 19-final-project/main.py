def total(expenses):
    return sum(expenses)


def amount(text):
    try:
        value = int(text)
    except ValueError:
        return None

    return value if value > 0 else None


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for value in expenses:
            file.write(f"{value}\n")


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            expenses = [int(line) for line in file if line.strip()]

        if any(value <= 0 for value in expenses):
            raise ValueError("Invalid saved amount")

        return expenses

    except FileNotFoundError:
        return []


def main():
    try:
        expenses = load("expenses.txt")
    except (ValueError, OSError):
        print("Error loading expenses. Data preserved.")
        return

    while True:
        print("1 - Add expense")
        print("2 - Show total")
        print("0 - Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            result = amount(input("Cents: "))

            if result is None:
                print("Invalid amount")
            else:
                updated = expenses + [result]

                try:
                    save("expenses.txt", updated)
                except OSError:
                    print("Error saving expenses")
                    return

                expenses = updated

        elif choice == "2":
            print(total(expenses))

        elif choice == "0":
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main()