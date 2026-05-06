def count_greater(s, n):
    count = 0
    for item in s:
        if item > n:
            count += 1
    return count

s = {52, 12, 81, 20, 35}
print("Count:", count_greater(s, 10))
