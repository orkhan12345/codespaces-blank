try:
    a = int(input())
    b = int(input())

    print(a + b)
    print(a - b)
    print(a * b)

    if b != 0:
        print(a / b)
    else:
        print("Do not divide by zero")

except ValueError:
    print("Invalid number")