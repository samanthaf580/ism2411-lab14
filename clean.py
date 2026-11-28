

# Exercise 1
import pandas as pd

df = pd.read_csv('data/messy_sales.csv')
print(df.info())
print(df.isnull().sum())

# 1. column 5, the quantity sold, is stored as float64 and not an integer.
# 2. column 3, the region, only has 4689 values, so 111 of them are missing.
# 3. column 4, unit price, is stored as a str instead of a float.
# 4. column 6, customer ID, has only 4438 values, so 362 of them are missing.


# Exercise 2
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(list(df.columns))

# Exercise 3
numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[numeric_cols] = df[numeric_cols].fillna(df[numeric_cols].mean())
print("Shape before dropping:", df.shape)
df = df.dropna(subset=['order_id', 'order_date'])
print("Shape after dropping:", df.shape)
print(df.isnull().sum())

# Exercise 4
df["order_date"] = pd.to_datetime(df["order_date"], errors='coerce')
print("Dates converted to NaT:", df["order_date"].isnull().sum())
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False).astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)
