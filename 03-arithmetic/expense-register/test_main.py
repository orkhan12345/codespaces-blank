from main import amount, total, save, load

assert amount("abc") is None
assert amount("0") is None
assert amount("-5") is None
assert amount("250") == 250

assert total([100, 250]) == 350
assert total([]) == 0

save("test_expenses.txt", [100, 250])
assert load("test_expenses.txt") == [100, 250]

print("OK")