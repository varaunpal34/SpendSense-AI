
import pandas as pd

# Load cleaned transactions
df = pd.read_csv("data/cleaned_transactions.csv")

print("Original Transactions:")
print(df)


# Function to categorise transactions
def categorize_transaction(description):

    description = description.lower()

    if "grocery" in description:
        return "Groceries"

    elif "petrol" in description:
        return "Transport"

    elif "restaurant" in description or "zomato" in description:
        return "Food"

    elif "electricity" in description or "internet" in description:
        return "Utilities"

    elif "shopping" in description:
        return "Shopping"

    elif "medical" in description or "pharmacy" in description:
        return "Healthcare"

    elif "salary" in description or "freelance" in description:
        return "Income"

    else:
        return "Others"


# Apply categorisation to every transaction
df["category"] = df["description"].apply(categorize_transaction)

print("\nCategorised Transactions:")
print(df[["description", "amount", "type", "category"]])


# Save categorised transactions
df.to_csv("data/categorized_transactions.csv", index=False)

print("\nCategorised dataset saved successfully!")

# Display category counts
print("\nTransactions by category:")
print(df["category"].value_counts())
