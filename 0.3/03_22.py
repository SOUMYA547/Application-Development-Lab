def pattern(s):
    n = len(s)
    for i in range(n):
        print(s[:n-i] + s[n-i-1::-1])
    for i in range(1, n):
        print(s[:i+1] + s[i::-1])

s = input("Enter string: ")
pattern(s)
