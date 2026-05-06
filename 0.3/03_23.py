def dec_to_base(n, b):
    digits = "0123456789ABCDEF"
    result = ""
    while n > 0:
        result = digits[n % b] + result
        n //= b
    return result

n = int(input("Enter decimal number: "))
b = int(input("Enter base: "))
print("Converted =", dec_to_base(n, b))
