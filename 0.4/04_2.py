def find_largest(lst):
    largest = lst[0]
    for item in lst:
        if item > largest:
            largest = item
    return largest

numbers = [40, 9, 23, 71, 53]
print("Largest element:", find_largest(numbers))
