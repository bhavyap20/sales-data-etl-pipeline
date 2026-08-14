import pandas as pd

# Path of the raw sales data
file_path = "data/raw/Sample - Superstore.csv"

# Extract data from CSV
df = pd.read_csv(file_path,encoding="latin1")

# Display basic information
print("Data extracted successfully!")

print("\nShape of the dataset:")
print(df.shape)

print("\nColumns in the dataset:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())
