def series(n):
    a = 1
    for i in range(n):
        print(a, end=" ")
        a = 2*a + 1

n = int(input("Enter n: "))
series(n)
