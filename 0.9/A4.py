import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
small_path = r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_small.csv"
large_path = r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_large.csv"
small_df = pd.read_csv(small_path)
large_df = pd.read_csv(large_path)
def train_and_evaluate(df, dataset_name):
    
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    y_pred = model.predict(X)
    
    mse = mean_squared_error(y, y_pred)
    r2 = r2_score(y, y_pred)
    
    slope = model.coef_[0]
    intercept = model.intercept_
    
    print("\n====================================")
    print(f"{dataset_name} RESULTS")
    print("====================================")
    print("Intercept :", intercept)
    print("Slope     :", slope)
    print("MSE       :", mse)
    print("R² Score  :", r2)
    plt.figure()
    plt.scatter(y, y_pred)
    plt.xlabel("Actual Prices")
    plt.ylabel("Predicted Prices")
    plt.title(f"{dataset_name} - Actual vs Predicted")
    plt.show()
    
    return {
        "Dataset": dataset_name,
        "Intercept": intercept,
        "Slope": slope,
        "MSE": mse,
        "R2 Score": r2
    }
small_results = train_and_evaluate(small_df, "SMALL DATASET")
large_results = train_and_evaluate(large_df, "LARGE DATASET")
comparison_df = pd.DataFrame([small_results, large_results])

print("\n====================================")
print("COMPARISON TABLE")
print("====================================")
print(comparison_df)
plt.figure()
plt.bar(comparison_df["Dataset"], comparison_df["R2 Score"])
plt.xlabel("Dataset")
plt.ylabel("R² Score")
plt.title("R² Score Comparison")
plt.show()
plt.figure()
plt.bar(comparison_df["Dataset"], comparison_df["MSE"])
plt.xlabel("Dataset")
plt.ylabel("Mean Squared Error")
plt.title("MSE Comparison")
plt.show()
