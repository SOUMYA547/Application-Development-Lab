def base_to_dec(num, b):
    digits = "0123456789ABCDEF"
    value = 0
    for digit in num:
        value = value * b + digits.index(digit.upper())
    return value

num = input("Enter number: ")
b = int(input("Enter base: "))
print("Decimal =", base_to_dec(num, b))
