def find(items, target):
    for i in range(len(items)):
        if items[i] == target:
            return i
    return -1

target = int(input())
print(find([4, 8, 2], target))