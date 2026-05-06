import pandas as pd

df = pd.read_csv(r"C:\Users\KIIT0001\Desktop\AD Lab\0.7\sales.csv")

df["Growth"] = df.groupby("Product")["Sales"].diff()

product = df.loc[df["Growth"].idxmax(), "Product"]

print("Highest Growth Product:", product)
