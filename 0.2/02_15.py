n = int(input("Enter number: "))

s = 0
temp = n

while temp > 0:
    d = temp % 10
    s += d**3
    temp //= 10

if s == n:
    print("Armstrong Number")
else:
    print("Not Armstrong")
