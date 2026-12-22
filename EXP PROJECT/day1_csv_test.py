
import pandas as pd

# Read our CSV file
df = pd.read_csv("data/transactions.csv")

# Display all transactions
print("ALL TRANSACTIONS:")
print(df)

# Display first five rows
print("\nFIRST FIVE TRANSACTIONS:")
print(df.head())

# Calculate total expenses
expenses = df[df["type"] == "Expense"]
print("\nTOTAL EXPENSES:")
print(expenses["amount"].sum())

# Calculate total income
income = df[df["type"] == "Income"]
print("\nTOTAL INCOME:")
print(income["amount"].sum())

# Display dataset information
print("\nDATASET INFORMATION:")
print(df.info())

# 1. Show the number of rows and columns
print("Shape:", df.shape)

# 2. Show all column names
print("Columns:", df.columns)

# 3. Show only transaction descriptions
print("Descriptions:")
print(df["description"])

# 4. Show expenses above Rs. 1000
print("Large expenses:")
print(df[(df["type"] == "Expense") & (df["amount"] > 1000)])

# 5. Calculate average transaction amount
print("Average transaction:")
print(df["amount"].mean())
