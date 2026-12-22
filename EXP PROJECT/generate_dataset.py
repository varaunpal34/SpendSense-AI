
import pandas as pd
import numpy as np
import os

# Reproducible random data
rng = np.random.default_rng(42)

os.makedirs("data", exist_ok=True)

categories = {
    "Groceries": (200, 2500),
    "Transport": (100, 1800),
    "Food": (150, 2000),
    "Utilities": (300, 3000),
    "Shopping": (300, 5000),
    "Healthcare": (200, 2500)
}

normal_transactions = []

# Generate 475 normal transactions
for i in range(475):

    date = pd.Timestamp("2026-01-01") + pd.Timedelta(
        days=int(rng.integers(0, 180))
    )

    if rng.random() < 0.20:

        transaction_type = "Income"
        category = "Income"

        if rng.random() < 0.7:
            description = "Salary"
            amount = rng.integers(18000, 50001)
        else:
            description = "Freelance Work"
            amount = rng.integers(2000, 15001)

    else:

        transaction_type = "Expense"

        category = rng.choice(list(categories.keys()))

        low, high = categories[category]

        amount = rng.integers(low, high + 1)

        description = category + " Transaction"

    normal_transactions.append({
        "date": date,
        "description": description,
        "amount": int(amount),
        "type": transaction_type,
        "category": category,
        "is_anomaly": 0
    })


# Generate 25 intentionally unusual expense transactions
unusual_transactions = []

for i in range(25):

    date = pd.Timestamp("2026-01-01") + pd.Timedelta(
        days=int(rng.integers(0, 180))
    )

    category = rng.choice(list(categories.keys()))

    low, high = categories[category]

    amount = int(rng.integers(high * 5, high * 12))

    unusual_transactions.append({
        "date": date,
        "description": "Unusual " + category + " Transaction",
        "amount": amount,
        "type": "Expense",
        "category": category,
        "is_anomaly": 1
    })


# Combine normal and unusual transactions
df = pd.DataFrame(
    normal_transactions + unusual_transactions
)

# Shuffle records
df = df.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

# Save dataset
df.to_csv(
    "data/synthetic_transactions.csv",
    index=False
)

print("Synthetic dataset created successfully!")

print("\nTotal transactions:", len(df))

print("\nNormal transactions:",
      len(df[df["is_anomaly"] == 0]))

print("Unusual transactions:",
      len(df[df["is_anomaly"] == 1]))

print("\nDataset preview:")
print(df.head(10))

print("\nDataset saved to:")
print("data/synthetic_transactions.csv")
