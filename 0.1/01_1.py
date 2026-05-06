
a = 10
b = 20
c = "Hello"

print("Variables created:", dir())

del a
print("After deleting 'a':", dir())

for var in list(globals().keys()):
    if not var.startswith("__"):
        del globals()[var]

print("After deleting all variables:", dir())
