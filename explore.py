# ISM2411 Lab 13 — First DataFrame — Retail Sales Explorer
# Name: Cooper Sekulits
# Run command: python3 explore.py

# SELF-ASSESSMENT

# 1. A boolean filter selects rows that meet a specific condition.
# For example, it can show only sales from the South region.

# 2. df["revenue"] returns a Series (one-dimensional).
# df[["revenue"]] returns a DataFrame (two-dimensional).
# The difference matters when a function requires a DataFrame.

# 3. Pandas makes it easier to organize, filter, calculate,
# and analyze large amounts of data quickly.

import pandas as pd

# EXERCISE 1 - Load it
print("\nEXERCISE 1 - Load it")

df = pd.read_csv('data/retail_sales.csv')

print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)


# EXERCISE 2 - Filter by region
print("\nEXERCISE 2 - Filter by region")

south = df[df['region'] == 'South']

print(len(south))
print(south.head())


# EXERCISE 3 - Top 5 by revenue
print("\nEXERCISE 3 - Top 5 by revenue")

print(df.sort_values('revenue', ascending=False).head(5))


# EXERCISE 4 - Two-condition filter
print("\nEXERCISE 4 - Two-condition filter")

big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]

print(len(big_south))
print(big_south.head())


# EXERCISE 5 - A new column
print("\nEXERCISE 5 - A new column")

df['per_unit'] = df['revenue'] / df['quantity']

print(df.head())
print(df['per_unit'].mean())


# EXERCISE 6 - Unique values
print("\nEXERCISE 6 - Unique values")

print(df['region'].unique())
print(df['region'].value_counts())


# EXERCISE 7 - Select columns
print("\nEXERCISE 7 - Select columns")

selected = df[['region', 'product', 'revenue']]

print(selected.shape)


# EXERCISE 8 - Save
print("\nEXERCISE 8 - Save")

df.to_csv('data/explored.csv', index=False)

print("Explored CSV file saved successfully!")
