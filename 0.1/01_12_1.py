amount = int(input("Enter amount (in rupees): "))

n100 = amount // 100
amount %= 100

n50 = amount // 50
amount %= 50

n10 = amount // 10

print("100 notes:", n100)
print("50 notes:", n50)
print("10 notes:", n10)
