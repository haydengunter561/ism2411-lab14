
import pandas as pd

# LAB 14 - Clean a Messy Sales CSV
# Name: Hayden Gunter

# SELF-ASSESSMENT
# 1. Filling missing values feels most ambiguous because the mean
#    might not accurately represent the missing transaction.
#    I would want more information about why the value is missing.
#
# 2. My comments explain why I dropped rows, filled missing values,
#    removed duplicates, and kept negative revenues.
#
# 3. I did not expect to find placeholder quantities of 9,999
#    or negative revenues representing customer returns.


# EXERCISE 1: INSPECT

df = pd.read_csv("data/messy_sales.csv")

print(df.info())
print(df.isnull().sum())

# Issues: missing values, inconsistent date formats,
# and columns containing incorrect data types.


# EXERCISE 2: STANDARDIZE COLUMN NAMES

df.columns = df.columns.str.lower().str.replace(" ", "_")

print(df.columns.tolist())


# EXERCISE 3: HANDLE MISSING VALUES

print("Shape before:", df.shape)

# Order ID and order date are essential identifiers.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)

# Fill missing numeric values with their column means.
for column in ["unit_price", "quantity_sold"]:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    df[column] = df[column].fillna(df[column].mean())


# EXERCISE 4: FIX TYPES

df["order_date"] = pd.to_datetime(
    df["order_date"], errors="coerce", format="mixed"
)

print("Invalid dates:", df["order_date"].isna().sum())

# Remove dollar signs and commas before converting prices.
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)

# Calculate revenue.
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)

print(df.dtypes)


# EXERCISE 5: CHECK DUPLICATES

print("Duplicates:", df.duplicated().sum())

df = df.drop_duplicates()

print("Shape after duplicates:", df.shape)


# EXERCISE 6: DESCRIBE

print(df.describe())

# Negative revenue represents customer returns.
# A large maximum may indicate unusually large orders.
# A quantity of 9999 is a placeholder, not a legitimate sale.
# Keep negative revenues because returns are real transactions.

df = df[df["quantity_sold"] != 9999]

print("Shape after removing placeholders:", df.shape)


# EXERCISE 7: SAVE

df.to_csv("data/clean_sales.csv", index=False)

# Reload without parsing dates first.
reloaded = pd.read_csv("data/clean_sales.csv")
print(reloaded.info())

# Reload with dates correctly parsed.
reloaded = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)

print(reloaded.info())

print("LAB 14 COMPLETE!")
