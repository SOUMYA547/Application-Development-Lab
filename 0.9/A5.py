# ============================================
# LOGISTIC REGRESSION IMPLEMENTATION
# ============================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# ============================================
# DATASET PATH
# ============================================

dataset_path = r"C:\Users\KIIT0001\OneDrive\Desktop\AD Lab\0.9\logistic_regression_dataset.csv"

# Load dataset
df = pd.read_csv(dataset_path)

# ============================================
# SPLIT FEATURES AND TARGET
# ============================================

X = df.iloc[:, :-1].values
y = df.iloc[:, -1].values

# ============================================
# TRAIN MODEL
# ============================================

model = LogisticRegression()
model.fit(X, y)

# Predictions
y_pred = model.predict(X)

# ============================================
# EVALUATION METRICS
# ============================================

accuracy = accuracy_score(y, y_pred)
conf_matrix = confusion_matrix(y, y_pred)
report = classification_report(y, y_pred)

# ============================================
# PRINT RESULTS IN TERMINAL
# ============================================

print("\n====================================")
print("LOGISTIC REGRESSION RESULTS")
print("====================================")

print("Intercept        :", model.intercept_)
print("Coefficients     :", model.coef_)
print("Accuracy         :", accuracy)

print("\nConfusion Matrix :\n", conf_matrix)
print("\nClassification Report:\n", report)

# ============================================
# ACTUAL vs PREDICTED GRAPH
# ============================================

plt.figure()
plt.scatter(range(len(y)), y, label="Actual")
plt.scatter(range(len(y_pred)), y_pred, marker='x', label="Predicted")
plt.xlabel("Sample Index")
plt.ylabel("Class Label")
plt.title("Actual vs Predicted Classes")
plt.legend()
plt.show()

# ============================================
# DECISION BOUNDARY (If 2 Features)
# ============================================

if X.shape[1] == 2:
    x_min, x_max = X[:, 0].min() - 1, X[:, 0].max() + 1
    y_min, y_max = X[:, 1].min() - 1, X[:, 1].max() + 1
    xx, yy = np.meshgrid(np.linspace(x_min, x_max, 100),
                         np.linspace(y_min, y_max, 100))
    
    Z = model.predict(np.c_[xx.ravel(), yy.ravel()])
    Z = Z.reshape(xx.shape)
    
    plt.figure()
    plt.contourf(xx, yy, Z, alpha=0.3)
    plt.scatter(X[:, 0], X[:, 1], c=y)
    plt.xlabel("Feature 1")
    plt.ylabel("Feature 2")
    plt.title("Decision Boundary")
    plt.show()
