
import pandas as pd

# Load categorised transactions
df = pd.read_csv("data/categorized_transactions.csv")

print("Financial Dataset:")
print(df.head())


# Calculate total income
total_income = df[df["type"] == "Income"]["amount"].sum()

# Calculate total expenses
total_expenses = df[df["type"] == "Expense"]["amount"].sum()

# Calculate remaining balance
balance = total_income - total_expenses

print("\nFINANCIAL SUMMARY")
print("Total Income: ₹", total_income)
print("Total Expenses: ₹", total_expenses)
print("Remaining Balance: ₹", balance)


# Select only expense transactions
expenses = df[df["type"] == "Expense"]

# Calculate spending by category
category_expenses = expenses.groupby("category")["amount"].sum()

print("\nCATEGORY-WISE EXPENSES")
print(category_expenses)



# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Extract month
df["month"] = df["date"].dt.strftime("%Y-%m")

# Calculate monthly expenses
monthly_expenses = (
    df[df["type"] == "Expense"]
    .groupby("month")["amount"]
    .sum()
)

print("\nMONTHLY EXPENSES")
print(monthly_expenses)
