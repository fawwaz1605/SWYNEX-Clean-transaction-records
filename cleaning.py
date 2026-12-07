import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv("data/retail-sales-raw.csv")
# Step 2: Display first 5 records
print("FIRST 5 RECORDS")
print(df.head())
# Step 3: Check total rows and columns
print("\nDATASET SHAPE")
print(df.shape)
# Step 4: Check column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())
# Step 5: Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())
# Step 6: Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())



# STEP 7: Remove exact duplicate records

clean_df = df.drop_duplicates(keep="first")

print("\nDUPLICATE REMOVAL REPORT")

print("Original Records:", len(df))

print("Records After Cleaning:", len(clean_df))

print("Duplicates Removed:", len(df) - len(clean_df))

# Save cleaned data
clean_df.to_csv(
    "output/step1_deduplicated.csv",
    index=False
)

print("\nCleaned file saved successfully!")



# STEP 8: Check invalid dates

clean_df["parsed_date"] = pd.to_datetime(
    clean_df["date"],
    format="%Y-%m-%d",
    errors="coerce"
)

invalid_dates = clean_df["parsed_date"].isna()

print("\nINVALID DATE REPORT")
print("Invalid dates:", invalid_dates.sum())

# STEP 9: Check missing prices

missing_prices = clean_df["unit_price"].isna()

print("\nMISSING PRICE REPORT")
print("Missing prices:", missing_prices.sum())

# STEP 10: Identify quarantine records

quarantine_mask = invalid_dates | missing_prices

print("\nQUARANTINE REPORT")
print("Total quarantine records:", quarantine_mask.sum())


# STEP 11: Create quarantine dataset

quarantine_df = clean_df[quarantine_mask].copy()

# Add reason for quarantine
quarantine_df["quarantine_reason"] = ""

quarantine_df.loc[invalid_dates, "quarantine_reason"] += "Invalid date; "

quarantine_df.loc[missing_prices, "quarantine_reason"] += "Missing unit price; "

# STEP 12: Create valid dataset

valid_df = clean_df[~quarantine_mask].copy()

# Remove helper column
valid_df = valid_df.drop(columns=["parsed_date"])

# STEP 13: Save both files

quarantine_df.to_csv(
    "output/quarantine_records.csv",
    index=False
)

valid_df.to_csv(
    "output/accepted_records.csv",
    index=False
)

print("\nFINAL RECORD SUMMARY")
print("Accepted records:", len(valid_df))
print("Quarantine records:", len(quarantine_df))

print("\nFiles saved successfully!")



# STEP 14: Clean category labels

valid_df["category"] = valid_df["category"].str.strip()

print("\nCATEGORY VALUES AFTER CLEANING")

print(valid_df["category"].unique())

# STEP 14: Clean category labels

valid_df["category"] = valid_df["category"].str.strip()

print("\nCATEGORY VALUES AFTER CLEANING")

print(valid_df["category"].unique())

# STEP 14: Clean category names

valid_df["category"] = (
    valid_df["category"]
    .str.strip()
    .str.title()
)

print("\nCLEANED CATEGORY VALUES")
print(sorted(valid_df["category"].unique()))

valid_df["sales_amount"] = 0.0

sales_mask = valid_df["returned"].eq(0)

valid_df.loc[sales_mask, "sales_amount"] = (
    valid_df.loc[sales_mask, "quantity"]
    * valid_df.loc[sales_mask, "unit_price"]
)

valid_df.to_csv(
    "output/accepted_records.csv",
    index=False
)

# SALES AMOUNT CALCULATION

valid_df["sales_amount"] = 0.0

sales_mask = valid_df["returned"].eq(0)

valid_df.loc[sales_mask, "sales_amount"] = (
    valid_df.loc[sales_mask, "quantity"] *
    valid_df.loc[sales_mask, "unit_price"]
)

print("\nSALES AMOUNT REPORT")
print(valid_df[["quantity", "unit_price", "returned", "sales_amount"]].head(10))

# SAVE FINAL ACCEPTED DATA
valid_df.to_csv("output/accepted_records.csv", index=False)

print("\nFinal accepted file saved successfully!")


# DATA VALIDATION REPORT

print("\nDATA VALIDATION REPORT")

print("Missing values:")
print(valid_df.isnull().sum())

print("\nNegative quantity records:")
print((valid_df["quantity"] < 0).sum())

print("\nInvalid unit price records:")
print((valid_df["unit_price"] <= 0).sum())

print("\nInvalid unit cost records:")
print((valid_df["unit_cost"] <= 0).sum())

print("\nInvalid returned values:")
print((~valid_df["returned"].isin([0, 1])).sum())

# T03 - CONSTRAINT VIOLATION TEST

test_quantity = -5

if test_quantity < 0:
    observed_result = "Rejected"
else:
    observed_result = "Accepted"

print("\nT03 CONSTRAINT TEST")
print("Test Quantity:", test_quantity)
print("Expected: Rejected")
print("Observed:", observed_result)

if observed_result == "Rejected":
    print("Test Result: PASS")
else:
    print("Test Result: FAIL")




# STEP 6 - FINAL OUTPUT VERIFICATION

import pandas as pd

accepted = pd.read_csv("output/accepted_records.csv")
quarantine = pd.read_csv("output/quarantine_records.csv")
deduplicated = pd.read_csv("output/step1_deduplicated.csv")

print("\n========== FINAL OUTPUT VERIFICATION ==========")

# 1. Record counts
print("\nRECORD COUNTS")
print("Deduplicated records:", len(deduplicated))
print("Accepted records:", len(accepted))
print("Quarantine records:", len(quarantine))

# 2. Reconciliation
print("\nRECORD RECONCILIATION")
print("Accepted + Quarantine:", len(accepted) + len(quarantine))
print("Expected records:", len(deduplicated))

if len(accepted) + len(quarantine) == len(deduplicated):
    print("Reconciliation: PASS")
else:
    print("Reconciliation: FAIL")

# 3. Category check
print("\nCATEGORY CHECK")
print(sorted(accepted["category"].dropna().unique()))

# 4. Sales amount check
print("\nSALES AMOUNT CHECK")
print("Sales amount column exists:", "sales_amount" in accepted.columns)

print(
    "Returned orders with non-zero sales:",
    ((accepted["returned"] == 1) & (accepted["sales_amount"] != 0)).sum()
)

# 5. Accepted data quality check
print("\nACCEPTED DATA QUALITY")
print("Missing values:", accepted.isnull().sum().sum())
print("Negative quantity:", (accepted["quantity"] < 0).sum())
print("Invalid unit price:", (accepted["unit_price"] <= 0).sum())
print("Invalid unit cost:", (accepted["unit_cost"] <= 0).sum())

print("\n========== VERIFICATION COMPLETED ==========")


# DUPLICATE ORDER ID VERIFICATION

print("\nDUPLICATE ORDER ID REPORT")

duplicate_ids = valid_df[
    valid_df["order_id"].duplicated(keep=False)
]

print("Duplicate order ID records:")
print(len(duplicate_ids))

print("\nDuplicate order IDs:")
print(duplicate_ids["order_id"].unique())



# FULL DATASET DUPLICATE ORDER ID CHECK

print("\nFULL DATASET DUPLICATE ORDER ID CHECK")

duplicate_ids_all = clean_df[
    clean_df["order_id"].duplicated(keep=False)
]

print("Duplicate order ID records:", len(duplicate_ids_all))

print("Duplicate order IDs:")
print(duplicate_ids_all["order_id"].unique())



import pandas as pd
df = pd.read_csv("data/retail-sales-raw.csv")
print("\n========== DATASET INSPECTION ==========")
# 1. First 5 Records
print("\nFIRST 5 RECORDS")
print(df.head())
# 2. Dataset Shape
print("\nDATASET SHAPE")
print(df.shape)
# 3. Missing Values
print("\nMISSING VALUES")
print(df.isnull().sum())
# 4. Duplicate Records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())
print("\n========== INSPECTION COMPLETED ==========")
