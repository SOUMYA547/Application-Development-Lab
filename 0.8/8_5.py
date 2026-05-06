import numpy as np

students = int(input("Enter number of students: "))
subjects = int(input("Enter number of subjects: "))
tests = int(input("Enter number of tests per subject: "))

marks = np.random.randint(0, 101, (students, subjects, tests))

print("\nGenerated Marks Array:\n", marks)

student_avg = marks.mean(axis=(1, 2))
print("\nStudent-wise Average Marks:")
for i, avg in enumerate(student_avg, 1):
    print(f"Student {i}: {avg:.2f}")

subject_avg = marks.mean(axis=2)
subject_highest = subject_avg.max(axis=0)

print("\nSubject-wise Highest Scores:")
for i, score in enumerate(subject_highest, 1):
    print(f"Subject {i}: {score:.2f}")

improvement = marks[:, :, -1] - marks[:, :, 0]
print("\nImprovement Matrix:\n", improvement)
