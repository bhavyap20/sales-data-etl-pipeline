import pandas as pd
import numpy as np

# Load raw sales data
file_path = "data/raw/Sample - Superstore.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("Starting data transformation...")

# --------------------------------------------------
# 1. Convert date columns to datetime
# --------------------------------------------------

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])


# --------------------------------------------------
# 2. Standardize column names
# --------------------------------------------------

df.columns = (
    df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
    .str.replace("-", "_")
)

print("\nColumn names standardized.")


# --------------------------------------------------
# 3. Check for invalid values
# --------------------------------------------------

invalid_quantity = (df["quantity"] <= 0).sum()
invalid_sales = (df["sales"] < 0).sum()

print("\nData validation checks:")
print("Invalid quantity records:", invalid_quantity)
print("Invalid sales records:", invalid_sales)


# --------------------------------------------------
# 4. Handle missing values
# --------------------------------------------------

missing_values = df.isnull().sum().sum()

print("Total missing values:", missing_values)

if missing_values > 0:
    df = df.dropna()


# --------------------------------------------------
# 5. Remove duplicate records
# --------------------------------------------------

duplicates = df.duplicated().sum()

print("Duplicate records:", duplicates)

if duplicates > 0:
    df = df.drop_duplicates()


# --------------------------------------------------
# 6. Create calculated columns
# --------------------------------------------------

df["shipping_days"] = (
    df["ship_date"] - df["order_date"]
).dt.days

df["sales_per_unit"] = np.where(
    df["quantity"] > 0,
    df["sales"] / df["quantity"],
    0
)


# --------------------------------------------------
# 7. Add useful date columns
# --------------------------------------------------

df["order_year"] = df["order_date"].dt.year

df["order_month"] = df["order_date"].dt.month

df["order_month_name"] = df["order_date"].dt.month_name()


# --------------------------------------------------
# 8. Save transformed data
# --------------------------------------------------

output_path = "data/processed/cleaned_sales.csv"

df.to_csv(output_path, index=False)

print("\nTransformation completed successfully!")
print("Processed data saved to:", output_path)

print("\nFinal dataset shape:")
print(df.shape)

print("\nFinal columns:")
print(df.columns.tolist())