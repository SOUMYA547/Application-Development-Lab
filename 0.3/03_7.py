def power(x, n):
    result = 1
    for i in range(n):
        result *= x
    return result

x = int(input("Enter x: "))
n = int(input("Enter n: "))
print("y =", power(x, n))
