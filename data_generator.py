import numpy as np
import pandas as pd
from tax_engine import calculate_tax
from anomaly import rule_based_anomaly

n = 1000

data = pd.DataFrame({
    "income": np.random.randint(200000, 2000000, n),
    "investment_80C": np.random.randint(0, 150000, n),
    "rent": np.random.randint(0, 200000, n),
})

# Tax calculation
data["taxable_income"] = data["income"] - data["investment_80C"]
data["tax"] = data["taxable_income"].apply(calculate_tax)

# Add noise (important for ML realism)
data["tax"] = data["tax"] + np.random.normal(0, 5000, n)

# Anomaly labeling
data["anomaly"] = data.apply(
    lambda row: rule_based_anomaly(row["income"], row["investment_80C"], row["rent"]),
    axis=1
)

data.to_csv("tax_data.csv", index=False)

print("Dataset generated!")