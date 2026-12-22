
import pandas as pd

from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import precision_score, recall_score, f1_score, accuracy_score

# Load synthetic dataset
df = pd.read_csv("data/synthetic_transactions.csv")

# Use expense transactions only
df = df[df["type"] == "Expense"].copy()

# Create features
df["day_of_week"] = pd.to_datetime(df["date"]).dt.day_of_week
df["day_of_month"] = pd.to_datetime(df["date"]).dt.day
df["category_code"] = df["category"].astype("category").cat.codes

features = [
    "amount",
    "day_of_week",
    "day_of_month",
    "category_code"
]

X = df[features]
y = df["is_anomaly"]

# Same train/test split for all models
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Compare contamination values
contamination_values = [0.05, 0.08, 0.10]

results = []

for value in contamination_values:

    model = IsolationForest(
        contamination=value,
        random_state=42
    )

    model.fit(X_train)

    predictions = model.predict(X_test)

    # Convert -1 (unusual) to 1 and 1 (normal) to 0
    predictions = [1 if p == -1 else 0 for p in predictions]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(y_test, predictions, zero_division=0)
    recall = recall_score(y_test, predictions, zero_division=0)
    f1 = f1_score(y_test, predictions, zero_division=0)

    results.append({
        "Contamination": value,
        "Accuracy": round(accuracy, 4),
        "Precision": round(precision, 4),
        "Recall": round(recall, 4),
        "F1 Score": round(f1, 4)
    })

# Display comparison
results_df = pd.DataFrame(results)

print("\nSPENDSENSE AI - MODEL COMPARISON")
print(results_df.to_string(index=False))

# Save results
results_df.to_csv("data/model_comparison.csv", index=False)

print("\nModel comparison saved successfully!")
