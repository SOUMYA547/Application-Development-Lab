import pandas as pd

# Create CSV
data = {
    "Name": ["Amit","Rina","Suman","Kiran","Rahul","Pooja","Aman","Sneha","Rohit","Neha"],
    "Maths": [78,45,60,30,88,92,55,67,40,73],
    "Science": [85,40,55,35,90,88,58,70,42,75],
    "English": [70,50,65,25,85,90,60,72,45,78]
}

df = pd.DataFrame(data)
df.to_csv("student_marks_10.csv", index=False)

# Read CSV
df = pd.read_csv("student_marks_10.csv")

# Calculations
df["Total"] = df["Maths"] + df["Science"] + df["English"]
df["Average"] = (df["Total"] / 3).round(2)
df["Result"] = df["Average"].apply(lambda x: "Pass" if x >= 50 else "Fail")

print(df)
