
import pandas as pd

# Read the original dataset
df = pd.read_csv("data/transactions.csv")

# Display the dataset
print("Original Dataset:")
print(df)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Remove duplicate transactions
df = df.drop_duplicates()

print("\nDataset after removing duplicates:")
print(df)



# STEP 3: Handle missing values

# Replace missing descriptions with "Unknown"
df["description"] = df["description"].fillna("Unknown")

# Remove rows where date, amount, or type is missing
df = df.dropna(subset=["date", "amount", "type"])

# Check missing values again
print("\nMissing values after cleaning:")
print(df.isnull().sum())


# STEP 4: Convert date column into datetime format

df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Display date format
print("\nDate column format:")
print(df["date"].dtype)

# Display dates
print("\nConverted dates:")
print(df["date"])



# STEP 5: Validate transaction amounts

# Convert amount column into numeric format
df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

# Remove rows with invalid amounts
df = df.dropna(subset=["amount"])

# Remove zero or negative amounts
df = df[df["amount"] > 0]

# Display cleaned transaction amounts
print("\nValidated transaction amounts:")
print(df["amount"])

# Display final number of transactions
print("\nTotal transactions:", len(df))


# STEP 6: Save cleaned dataset

df.to_csv("data/cleaned_transactions.csv", index=False)

print("\nCleaned dataset saved successfully!")
