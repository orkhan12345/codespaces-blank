with open("data/numbers.txt", encoding="utf-8") as file:
    total = sum(int(line.strip()) for line in file)

print(total)