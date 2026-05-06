import pandas as pd

# -----------------------------
# Create sales CSV file
# -----------------------------
sales_data = {
    "Product": ["Pen","Pencil","Pen","Eraser","Pencil",
                "Pen","Marker","Eraser","Marker","Pencil"],
    "Sales": [100,150,120,80,170,130,200,90,180,160]
}

df = pd.DataFrame(sales_data)

# Save CSV
df.to_csv("sales_data_10.csv", index=False)

# -----------------------------
# Read CSV file
# -----------------------------
df = pd.read_csv("sales_data_10.csv")

# (Safety) Remove extra spaces in column names
df.columns = df.columns.str.strip()

# -----------------------------
# GroupBy analysis
# -----------------------------
result = df.groupby("Product").agg(
    Total_Sales=("Sales", "sum"),
    Average_Sales=("Sales", "mean")
)

# Round average sales
result["Average_Sales"] = result["Average_Sales"].round(2)

# -----------------------------
# Output
# -----------------------------
print("\n--- Sales Data GroupBy Analysis ---")
print(result)
