import string

sentence = "CPP is more powerful!"
words = sentence.split()

result = []
for word in words:
    clean = word.strip(string.punctuation)
    result.append(clean[::-1])

print(" ".join(result))
