# Import libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Load datasets
small_df = pd.read_csv(r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_small.csv")
large_df = pd.read_csv(r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_large.csv")

def train_and_evaluate(df, dataset_name):
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values
    
    model = LinearRegression()
    model.fit(X, y)
    y_pred = model.predict(X)
    
    mse = mean_squared_error(y, y_pred)
    r2 = r2_score(y, y_pred)
    
    slope = model.coef_
    intercept = model.intercept_
    
    print(f"\n===== {dataset_name} RESULTS =====")
    print("Intercept:", intercept)
    print("Slope (Coefficient):", slope)
    print("Mean Squared Error (MSE):", mse)
    print("R² Score:", r2)
    
    # Plot Actual vs Predicted
    plt.figure()
    plt.scatter(y, y_pred)
    plt.xlabel("Actual Prices")
    plt.ylabel("Predicted Prices")
    plt.title(f"{dataset_name}: Actual vs Predicted")
    plt.show()
    
    return {
        "Dataset": dataset_name,
        "Intercept": intercept,
        "Slope": slope[0],
        "MSE": mse,
        "R2 Score": r2
    }

# Train models
small_results = train_and_evaluate(small_df, "Small Dataset")
large_results = train_and_evaluate(large_df, "Large Dataset")

# Create comparison DataFrame
comparison_df = pd.DataFrame([small_results, large_results])

print("\n===== COMPARISON TABLE =====")
print(comparison_df)

# Plot R2 Comparison
plt.figure()
plt.bar(comparison_df["Dataset"], comparison_df["R2 Score"])
plt.xlabel("Dataset")
plt.ylabel("R² Score")
plt.title("R² Score Comparison")
plt.show()

# Plot MSE Comparison
plt.figure()
plt.bar(comparison_df["Dataset"], comparison_df["MSE"])
plt.xlabel("Dataset")
plt.ylabel("Mean Squared Error")
plt.title("MSE Comparison")
plt.show()

comparison_df
