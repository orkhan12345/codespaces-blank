def is_adult(age):
    return age >= 18


for age in [17, 18, 19]:
    print(age, is_adult(age))

assert not is_adult(17)
assert is_adult(18)
assert is_adult(19)