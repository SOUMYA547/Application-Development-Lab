t = (1, 3, 5, 7, 9)
key = 6
found = False

for item in t:
    if item == key:
        found = True
        break

if found:
    print("Element found")
else:
    print("Element not found")
