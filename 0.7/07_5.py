lst = [53, 11, 36, 94, 28]
k = 2

k %= len(lst)
rotated = lst[-k:] + lst[:-k]
print("Rotated List:", rotated)

longest = current = [rotated[0]]

for i in range(1, len(rotated)):
    if rotated[i] > rotated[i - 1]:
        current.append(rotated[i])
    else:
        if len(current) > len(longest):
            longest = current
        current = [rotated[i]]

if len(current) > len(longest):
    longest = current

print("Longest Increasing Subsequence:", longest)
