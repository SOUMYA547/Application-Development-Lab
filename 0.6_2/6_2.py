import pandas as pd

print("Program started...")

# -----------------------------
# Create CSV file
# -----------------------------
employee_data = {
    "EmpID": [101,102,103,104,105,106,107,108,109,110],
    "Name": ["Ravi","Anita","Suresh","Meena","Kunal",
             "Priya","Ajay","Sunita","Manoj","Kavita"],
    "Experience": [6,3,8,2,5,1,10,4,7,3],
    "Salary": [50000,40000,60000,35000,45000,
               32000,70000,38000,58000,42000]
}

df = pd.DataFrame(employee_data)

# Save CSV
df.to_csv("employee_salary_10.csv", index=False)
print("CSV created")

# -----------------------------
# Read CSV file
# -----------------------------
df = pd.read_csv("employee_salary_10.csv")
print("CSV read successfully")

# -----------------------------
# Salary increment logic
# -----------------------------
df["New_Salary"] = df.apply(
    lambda r: r["Salary"] * 1.10 if r["Experience"] >= 5 else r["Salary"] * 1.05,
    axis=1
)

# -----------------------------
# Display output
# -----------------------------
print("\n--- Employee Salary Increment Output ---")
print(df)

input("\nPress Enter to exit...")
