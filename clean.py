

# Exercise 1
from turtle import Shape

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

# Exercise 5
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# Exercise 6
print(df.describe())

# 1. the first suspicous value i noticed was the -3268.0 in the revenue column, which is not possible since revenue cannot be negative. 
# A business solution would be that it is a retuen value/refund.
# 
# 2.  The second suspicious value is the unusually high max value of 59994.0. This could be caused by the incorrect quantity input of 9999 being multiplied
# by the price, which causes this value to be high when compared with the median revenue. 

df = df[df["quantity_sold"] != 9999]
print("Shape after removing incorrect quantities:", df.shape)

# this will remove the 9999 placeholders.


# Exercise 7
df.to_csv("data/cleaned_sales.csv", index=False)
df_check = pd.read_csv("data/cleaned_sales.csv")
print(df_check.info())
df_check = pd.read_csv("data/cleaned_sales.csv", parse_dates=["order_date"])
print(df_check.info())
