def factorial(n):
    f = 1
    for i in range(1, n+1):
        f *= i
    return f

def is_strong(n):
    temp, s = n, 0
    while temp > 0:
        digit = temp % 10
        s += factorial(digit)
        temp //= 10
    return s == n

n = int(input("Enter number: "))
print("Strong:", is_strong(n))
