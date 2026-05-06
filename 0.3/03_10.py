def prime_factors(n):
    factors = []
    i = 2
    while i*i <= n:
        if n % i == 0:
            factors.append(i)
            while n % i == 0:
                n //= i
        i += 1
    if n > 1:
        factors.append(n)
    return factors

n = int(input("Enter number: "))
print("Prime factors:", prime_factors(n))
