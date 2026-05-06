def count_odd(t):
    count = 0
    for item in t:
        if item % 2 != 0:
            count += 1
    return count

t = (2, 5, 83, 11, 141)
print("Odd elements count:", count_odd(t))
