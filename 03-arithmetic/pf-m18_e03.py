d = {}
for char in "baba":
    d[char] = d.get(char, 0) + 1
print(d)