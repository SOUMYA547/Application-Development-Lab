def pattern(n):
    for i in range(n):
        for j in range(i+1):
            print(chr(ord('A') + i - j), end=" ")
        print()

n = int(input("Enter n: "))
pattern(n)
