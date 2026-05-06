set1 = {10, 20, 30}
set2 = {30, 40, 50}
common = set()

for item in set1:
    if item in set2:
        common.add(item)

print("Common elements:", common)
