# Import libraries
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Reload datasets
small_df = pd.read_csv(r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_small.csv")
large_df = pd.read_csv(r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\house_price_dataset_large.csv")

def train_and_evaluate(df, dataset_name):
    # Split features and target
    X = df.iloc[:, :-1].values
    y = df.iloc[:, -1].values
    
    # Train model
    model = LinearRegression()
    model.fit(X, y)
    
    # Predictions
    y_pred = model.predict(X)
    
    # Evaluation metrics
    mse = mean_squared_error(y, y_pred)
    r2 = r2_score(y, y_pred)
    
    # Extract slope (coefficients) and intercept
    slope = model.coef_
    intercept = model.intercept_
    
    print(f"\n===== {dataset_name} RESULTS =====")
    print("Intercept:", intercept)
    print("Slope (Coefficients):", slope)
    print("Mean Squared Error (MSE):", mse)
    print("R² Score:", r2)
    
    return {
        "Dataset": dataset_name,
        "Intercept": intercept,
        "Slope": slope,
        "MSE": mse,
        "R2 Score": r2
    }

# Train both datasets
small_results = train_and_evaluate(small_df, "Small Dataset")
large_results = train_and_evaluate(large_df, "Large Dataset")

# Create comparison table
comparison_df = pd.DataFrame([small_results, large_results])

comparison_df
