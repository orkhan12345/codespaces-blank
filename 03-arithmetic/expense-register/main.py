def total(expenses):
    return sum(expenses)


def amount(text):
    try:
        n = int(text)
        if n > 0:
            return n
    except ValueError:
        pass
    return None


def load(path):
    try:
        with open(path, encoding="utf-8") as file:
            return [int(line.strip()) for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save(path, expenses):
    with open(path, "w", encoding="utf-8") as file:
        for value in expenses:
            file.write(str(value) + "\n")


def main():
    try:
        expenses = load("expenses.txt")
    except (ValueError, OSError):
        print("Invalid data file")
        return

    while True:
        choice = input("1 add, 2 total, 0 exit: ")

        if choice == "1":
            result = amount(input("Cents: "))

            if result is None:
                print("Invalid amount")
            else:
                expenses.append(result)
                save("expenses.txt", expenses)

        elif choice == "2":
            print(total(expenses))

        elif choice == "0":
            break

        else:
            print("Unknown option")


if __name__ == "__main__":
    main()