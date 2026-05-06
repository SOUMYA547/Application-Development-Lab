def factorial(n):
    f = 1
    for i in range(1, n+1):
        f *= i

    return f

n = int(input("Enter Number: "))
print("Factorial =", factorial(n))