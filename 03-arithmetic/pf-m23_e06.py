try:
    a = float(input())
    b = float(input())
    print(a / b)
except ZeroDivisionError:
    print("Do not divide by zero")
except ValueError:
    print("Invalid number")