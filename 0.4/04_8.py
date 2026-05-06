def is_palindrome(s):
    rev = s[::-1]
    if s == rev:
        return True
    else:
        return False

word = "malayala"

if is_palindrome(word):
    print("Palindrome")
else:
    print("Not a palindrome")
