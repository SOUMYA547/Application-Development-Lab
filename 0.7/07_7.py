marks = {'Trish': 77, 'Rajesh': 65, 'Sumanta': 80, 'Snehal': 80}

avg = sum(marks.values()) / len(marks)

for student in marks:
    if marks[student] < avg:
        marks[student] = round(marks[student] * 1.05, 2)

print(marks)
