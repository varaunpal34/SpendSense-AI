
import pandas as pd

from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)

# Load synthetic dataset
df = pd.read_csv("data/synthetic_transactions.csv")

# Select expense transactions only
df = df[df["type"] == "Expense"].copy()

# Prepare date features
df["date"] = pd.to_datetime(df["date"])

df["day_of_week"] = df["date"].dt.dayofweek
df["day_of_month"] = df["date"].dt.day

# Encode categories
df["category_code"] = (
    df["category"].astype("category").cat.codes
)

# Machine learning features
X = df[
    [
        "amount",
        "day_of_week",
        "day_of_month",
        "category_code"
    ]
]

# Ground-truth labels
y = df["is_anomaly"]

# Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

# Train Isolation Forest
model = IsolationForest(
    contamination=0.05,
    random_state=42
)

model.fit(X_train)

# Predict test data
predictions = model.predict(X_test)

# Convert predictions:
# -1 = unusual (1)
#  1 = normal (0)

predictions = [
    1 if value == -1 else 0
    for value in predictions
]

# Calculate performance metrics
accuracy = accuracy_score(y_test, predictions)

precision = precision_score(
    y_test,
    predictions,
    zero_division=0
)

recall = recall_score(
    y_test,
    predictions,
    zero_division=0
)

f1 = f1_score(
    y_test,
    predictions,
    zero_division=0
)

# Display results
print("\nMODEL EVALUATION RESULTS")

print("-------------------------")

print("Accuracy:", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall:", round(recall, 4))
print("F1 Score:", round(f1, 4))

# Confusion matrix
print("\nCONFUSION MATRIX")

print(
    confusion_matrix(
        y_test,
        predictions
    )
)

# Detailed classification report
print("\nCLASSIFICATION REPORT")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

# Create confusion matrix visualization
cm = confusion_matrix(y_test, predictions)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Normal", "Unusual"]
)

display.plot()

plt.title("SpendSense AI - Confusion Matrix")

plt.savefig(
    "data/confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Confusion matrix chart saved successfully!")
import matplotlib.pyplot as plt
from sklearn.metrics import ConfusionMatrixDisplay

cm = confusion_matrix(y_test, predictions)

display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Normal", "Unusual"]
)

display.plot()

plt.title("SpendSense AI - Confusion Matrix")

plt.savefig(
    "data/confusion_matrix.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Confusion matrix chart saved successfully!")