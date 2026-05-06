import pandas as pd
import numpy as np

# Create CSV file
data = {
    "Name": ["Rahul","Pooja","Aman","Sneha","Rohit",
             "Neha","Vikas","Anjali","Karan","Isha"],
    "Marks": [85, np.nan, 78, np.nan, 90, 88, np.nan, 72, 69, np.nan]
}

pd.DataFrame(data).to_csv("missing_marks_10.csv", index=False)

# Read CSV file
df = pd.read_csv("missing_marks_10.csv")

# Convert Marks to numeric
df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")

# Calculate mean
mean_marks = df["Marks"].mean()

# Fill missing values
df["Marks"] = df["Marks"].fillna(round(mean_marks, 2))

print("\n--- Handling Missing Values Output ---")
print(df)
