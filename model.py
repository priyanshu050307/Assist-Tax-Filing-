import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Load data
data = pd.read_csv("tax_data.csv")

X = data[["income", "investment_80C", "rent"]]

# Train Isolation Forest
model = IsolationForest(contamination=0.05, random_state=42)
model.fit(X)

# Save model
joblib.dump(model, "anomaly_model.pkl")

print("Isolation Forest model trained and saved!")