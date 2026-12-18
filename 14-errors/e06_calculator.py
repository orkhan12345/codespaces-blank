def divide(left, right):
    try:
        a = float(left)
        b = float(right)
        return a / b
    except ValueError:
        return "Invalid number"
    except ZeroDivisionError:
        return "Do not divide by zero"


print(divide("8", "2"))
print(divide("abc", "2"))
print(divide("8", "0"))