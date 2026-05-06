def number_properties(n):
    factors = [i for i in range(1, n + 1) if n % i == 0]
    factor_count = len(factors)
    factor_sum = sum(factors)
    perfect = "Yes" if sum(factors[:-1]) == n else "No"
    return factor_count, factor_sum, perfect

n = int(input("Enter number: "))
count, total, perfect = number_properties(n)

print("Factors:", count)
print("Sum:", total)
print("Perfect Number:", perfect)
