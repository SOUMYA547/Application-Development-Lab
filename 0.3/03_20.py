def pattern(n):
    for i in range(n, 0, -1):
        for j in range(1, i+1):
            print(j, end=" ")
        for j in range(i-1, 0, -1):
            print(j, end=" ")
        print()

n = int(input("Enter n: "))
pattern(n)
