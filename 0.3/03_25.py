b = input("Enter binary number: ")

decimal = int(b, 2)
octal = oct(decimal)[2:]
hexa = hex(decimal)[2:].upper()

print("Octal:", octal)
print("Hexa:", hexa)
