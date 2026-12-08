while True:
    try:
        n = int(input())
        if n > 0:
            break
        print("The number must be positive")
    except ValueError:
        print("Try again")

print(n)