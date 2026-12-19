try:
    with open("missing.txt", "r", encoding="utf-8") as file:
        text = file.read()
except FileNotFoundError:
    text = ""

print(len(text))