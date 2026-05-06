m1 = int(input("Mark 1: "))
m2 = int(input("Mark 2: "))
m3 = int(input("Mark 3: "))

total = m1 + m2 + m3
avg = total / 3

print("Total =", total)
print("Average =", avg)

if avg >= 90:
    print("Grade: O")
elif avg >= 80:
    print("Grade: E")
elif avg >= 70:
    print("Grade: A")
elif avg >= 60:
    print("Grade: B")
elif avg >= 50:
    print("Grade: C")
else:
    print("Grade: F")
