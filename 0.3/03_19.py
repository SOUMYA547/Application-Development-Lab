def pattern(n):
    for i in range(1, n+1):
        if i % 2 == 1:
            for j in range(1, i+1):
                print(j, end=" ")
        else:
            for j in range(i, 0, -1):
                print(j, end=" ")
        print()

n = int(input("Enter n: "))
pattern(n)
