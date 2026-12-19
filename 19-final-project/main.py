def total(expenses):
    return sum(expenses)


def main():
    expenses = []

    while True:
        print("1 - Add expense")
        print("2 - Show total")
        print("0 - Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            amount = int(input("Enter amount in cents: "))
            expenses.append(amount)
        elif choice == "2":
            print(total(expenses))
        elif choice == "0":
            break
        else:
            print("Unknown option")


if __name__ == "__main__":
    main()
    