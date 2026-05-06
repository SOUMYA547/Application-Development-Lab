import pandas as pd

n = int(input("Enter number of products: "))

products = []

for i in range(n):
    print(f"\nEnter details for Product {i+1}")
    pid = input("Product ID: ")
    name = input("Name: ")
    category = input("Category: ")
    stock = int(input("Stock: "))
    reorder = int(input("Reorder Level: "))
    price = float(input("Unit Price: "))
    supplier = input("Supplier: ")

    products.append([pid, name, category, stock, reorder, price, supplier])

df = pd.DataFrame(products, columns=[
    "Product ID", "Name", "Category", "Stock",
    "Reorder Level", "Unit Price", "Supplier"
])

df["Inventory Value"] = df["Stock"] * df["Unit Price"]

print("\n--- Inventory Data ---")
print(df)

print("\n--- Reorder Alerts ---")
alerts = df[df["Stock"] < df["Reorder Level"]]
if alerts.empty:
    print("No items need reorder.")
else:
    print(alerts[["Name", "Stock", "Reorder Level"]])

print("\n--- Category-wise Distribution ---")
category_percent = df["Category"].value_counts(normalize=True) * 100
print(category_percent)

print("\n--- Supplier-wise Inventory Value ---")
supplier_report = df.groupby("Supplier")["Inventory Value"].sum()
print(supplier_report)
