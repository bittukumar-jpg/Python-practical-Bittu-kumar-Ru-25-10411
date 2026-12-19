# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 5
# Question Number: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Stationery", "Notebook", 5, 60],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 1, 900],
    [1004, "2026-01-04", "West", "Lifestyle", "Bottle", 3, 250],
    [1005, "2026-01-05", "North", "Stationery", "Pen", 10, 20],
    [1006, "2026-01-06", "South", "Electronics", "Mouse", 4, 500],
    [1007, "2026-01-07", "East", "Lifestyle", "Bag", 2, 700],
    [1008, "2026-01-08", "West", "Stationery", "Notebook", np.nan, 60],
    [1009, "2026-01-09", "North", "Electronics", "Keyboard", 2, 900],
    [1010, "2026-01-10", "South", "Lifestyle", "Bottle", 1, np.nan],
    [1011, "2026-01-11", "East", "Stationery", "Pen", 8, 20],
    [1012, "2026-01-12", "West", "Electronics", "Mouse", 3, 500],
    [1013, "2026-01-13", "North", "Lifestyle", "Bag", 1, 700],
    [1014, "2026-01-14", "South", "Stationery", "Notebook", 6, 60],
    [1015, "2026-01-15", "East", "Electronics", "Keyboard", 2, 900],
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Stationery", "Notebook", 5, 60]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
print("--- ORIGINAL DATA ---")
print(df)

df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Date"] = pd.to_datetime(df["Date"])

# Series arithmetic creates Total_Sales from aligned row indexes.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\n--- CLEANED DATA ---")
print(df)
print("\nRows selected with loc:")
print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst five rows selected with iloc:")
print(df.iloc[:5])

print("\n--- SUMMARY BY REGION ---")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- SUMMARY BY CATEGORY ---")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
