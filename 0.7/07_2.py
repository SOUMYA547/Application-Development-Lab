n = int(input("Enter n: "))
result = []
both_count = 0

def is_palindrome(num):
    return str(num) == str(num)[::-1]

def is_armstrong(num):
    s = sum(int(d)**len(str(num)) for d in str(num))
    return s == num

for i in range(1, n + 1):
    p = is_palindrome(i)
    a = is_armstrong(i)
    if p or a:
        result.append(i)
    if p and a:
        both_count += 1

print("Palindrome or Armstrong Numbers:", *result)
print("Count satisfying both:", both_count)
