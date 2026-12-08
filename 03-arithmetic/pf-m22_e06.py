def sort_list(items):
    for end in range(len(items) - 1, 0, -1):
        for i in range(end):
            if items[i] > items[i + 1]:
                items[i], items[i + 1] = items[i + 1], items[i]
    return items

a = [5, 2, 5, -1]
print(sort_list(a.copy()))
print(sorted(a))