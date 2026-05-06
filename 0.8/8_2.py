rows = int(input("Enter number of rows: "))
alphabet = 'BCDFGHJKLMNPQRSTVWXYZ'
index = 0

for i in range(rows):
    print(" " * (rows - i), end="")
    for j in range(i + 1):
        print(alphabet[index], end=" ")
        index += 1
    print()
