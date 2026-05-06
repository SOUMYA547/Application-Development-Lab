
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

small_path = r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_small.csv"
large_path = r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_large.csv"

small_df = pd.read_csv(small_path)
large_df = pd.read_csv(large_path)

def train_and_evaluate(df):
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    y_pred = model.predict(X)
    
    mse = mean_squared_error(y, y_pred)
    r2 = r2_score(y, y_pred)
    
    return model, mse, r2, y, y_pred

small_model, small_mse, small_r2, small_y, small_pred = train_and_evaluate(small_df)
large_model, large_mse, large_r2, large_y, large_pred = train_and_evaluate(large_df)

plt.figure()
plt.scatter(small_y, small_pred)
plt.xlabel("Actual Prices (Small Dataset)")
plt.ylabel("Predicted Prices")
plt.title("Small Dataset: Actual vs Predicted")
plt.show()

plt.figure()
plt.scatter(large_y, large_pred)
plt.xlabel("Actual Prices (Large Dataset)")
plt.ylabel("Predicted Prices")
plt.title("Large Dataset: Actual vs Predicted")
plt.show()

small_mse, small_r2, large_mse, large_r2
