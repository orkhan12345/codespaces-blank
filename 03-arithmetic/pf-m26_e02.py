def status(age):
    if age < 0:
        return "Error"
    if age >= 18:
        return "Adult"
    return "Minor"

age = int(input())
print(status(age))