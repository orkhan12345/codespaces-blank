def bubble(values):
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if values[i] > values[i + 1]:
                values[i], values[i + 1] = values[i + 1], values[i]
                swapped = True
        if not swapped:
            break
    return values


original = [5, 2, 5, -1]
result = bubble(original.copy())

print(result)
assert result == sorted(original)