def hcf(a, b):
    while b != 0:
        a, b = b, a % b
    return a

def lcm(a, b):
    return (a * b) // hcf(a, b)

x = int(input("Enter number 1: "))
y = int(input("Enter number 2: "))

print("HCF =", hcf(x, y))
print("LCM =", lcm(x, y))
