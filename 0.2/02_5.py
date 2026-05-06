num = int(input("Enter 3-digit number: "))

rev = int(str(num)[::-1])

if num == rev:
    print("Palindrome")
else:
    print("Not Palindrome")
