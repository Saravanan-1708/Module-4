d = {'banana': 'yellow', 'apple': 'red', 'cherry': 'dark red', 'grape': 'purple'}

sorted_by_keys = dict(sorted(d.items()))
sorted_by_values = dict(sorted(d.items(), key=lambda item: item[1]))

print("Original dictionary:", d)
print("Sorted by keys:", sorted_by_keys)
print("Sorted by values:", sorted_by_values)