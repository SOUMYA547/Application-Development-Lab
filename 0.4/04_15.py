marks = {"Math": 98, "Science": 95, "English": 67, "History": 40}
count = 0
n = 50

for value in marks.values():
    if value > n:
        count += 1

print("Count:", count)
