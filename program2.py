dict1 = {'a': 1, 'b': 2, 'c': 3}
dict2 = {'c': 30, 'd': 4, 'e': 5}

def merge(d1, d2):
    return {**d1, **d2}

result = merge(dict1, dict2)

print("Merged dictionary:", result)