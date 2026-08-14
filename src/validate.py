import pandas as pd

# Path of the processed data
file_path = "data/processed/cleaned_sales.csv"

# Load processed data
df = pd.read_csv(file_path)

print("STARTING DATA VALIDATION")
print("=" * 50)

# Track validation status
validation_passed = True


# --------------------------------------------------
# 1. Check for missing values
# --------------------------------------------------

missing_values = df.isnull().sum().sum()

if missing_values == 0:
    print("✓ Missing value check: PASSED")
else:
    print("✗ Missing value check: FAILED")
    print("  Missing values:", missing_values)
    validation_passed = False


# --------------------------------------------------
# 2. Check for duplicate records
# --------------------------------------------------

duplicates = df.duplicated().sum()

if duplicates == 0:
    print("✓ Duplicate check: PASSED")
else:
    print("✗ Duplicate check: FAILED")
    print("  Duplicate records:", duplicates)
    validation_passed = False


# --------------------------------------------------
# 3. Check quantity values
# --------------------------------------------------

invalid_quantity = (df["quantity"] <= 0).sum()

if invalid_quantity == 0:
    print("✓ Quantity check: PASSED")
else:
    print("✗ Quantity check: FAILED")
    print("  Invalid quantity records:", invalid_quantity)
    validation_passed = False


# --------------------------------------------------
# 4. Check sales values
# --------------------------------------------------

invalid_sales = (df["sales"] < 0).sum()

if invalid_sales == 0:
    print("✓ Sales check: PASSED")
else:
    print("✗ Sales check: FAILED")
    print("  Invalid sales records:", invalid_sales)
    validation_passed = False


# --------------------------------------------------
# 5. Check shipping days
# --------------------------------------------------

invalid_shipping = (df["shipping_days"] < 0).sum()

if invalid_shipping == 0:
    print("✓ Shipping days check: PASSED")
else:
    print("✗ Shipping days check: FAILED")
    print("  Invalid shipping records:", invalid_shipping)
    validation_passed = False


# --------------------------------------------------
# Final validation result
# --------------------------------------------------

print("\n" + "=" * 50)

if validation_passed:
    print("DATA VALIDATION PASSED")
    print("Data is ready to be loaded into MySQL.")
else:
    print("DATA VALIDATION FAILED")
    print("Please fix the data before loading it into MySQL.")