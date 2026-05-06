import pandas as pd

# Create CSV file
data = {
    "Name": ["Amit","Rina","Suman","Kiran","Rahul",
             "Pooja","Aman","Sneha","Rohit","Neha"],
    "Attendance": [82,68,90,70,76,88,60,95,72,85]
}

pd.DataFrame(data).to_csv("attendance_10.csv", index=False)

# Read CSV file
df = pd.read_csv("attendance_10.csv")

# Students with attendance < 75%
shortage = df[df["Attendance"] < 75]

print("\n--- Attendance Shortage Output ---")
print(shortage)

# Count students
count = shortage.shape[0]
print("\nTotal students with attendance < 75% :", count)
