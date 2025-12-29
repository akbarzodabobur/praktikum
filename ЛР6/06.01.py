def flatten(lst):
    result = []
    for item in lst:
        if isinstance(item, list):
            result.extend(flatten(item))  # рекурсивный вызов
        else:
            result.append(item)
    return result
data = [1, [2, [3, 4]], 5]
print(flatten([1, [2, 3], [[4], 5], 6]))
