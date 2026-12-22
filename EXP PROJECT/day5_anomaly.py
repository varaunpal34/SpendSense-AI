
import pandas as pd
from sklearn.ensemble import IsolationForest

# Load categorised transactions
df = pd.read_csv("data/categorized_transactions.csv")

print("Transactions loaded successfully!")
print(df.head())


# Select transaction amount as the first ML feature
X = df[["amount"]]

print("\nData prepared for machine learning:")
print(X)


# Create the Isolation Forest model
model = IsolationForest(
    contamination=0.10,
    random_state=42
)

# Train the model
model.fit(X)

print("\nIsolation Forest model trained successfully!")


# Predict unusual transactions
df["anomaly"] = model.predict(X)

# Convert predictions into readable labels
df["anomaly_status"] = df["anomaly"].map({
    1: "Normal",
    -1: "Unusual"
})

print("\nANOMALY DETECTION RESULTS:")
print(df[["description", "amount", "anomaly_status"]])
