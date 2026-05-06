def pattern(n):
    for i in range(n):
        for j in range(i+1):
            print((i+j) % 2, end=" ")
        print()

n = int(input("Enter n: "))
pattern(n)
