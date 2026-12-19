# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 4
# Question Number: 4.3
# NumPy Numerical Weather/Sales Matrix Analyzer

import numpy as np

np.random.seed(42)  # Makes sample results repeatable.
data_1d = np.random.randint(100, 1000, size=120)
sales = data_1d.reshape(30, 4)
weekly_view = sales.reshape(3, 10, 4)

print("--- 30 DAYS x 4 STORES ---")
print(sales)
print("\nWeekly view shape:", weekly_view.shape)

print("\nDaily totals:", sales.sum(axis=1))
print("Store totals:", sales.sum(axis=0))
print("Store averages:", sales.mean(axis=0))
print("Store standard deviations:", sales.std(axis=0))
print("Best store index (0-based):", sales.sum(axis=0).argmax())

print("\nFirst week data:\n", weekly_view[0])
print("Store 2 values for all days:", sales[:, 1])

threshold = np.percentile(sales, 90)
outliers = sales[sales > threshold]
print("\n90th percentile:", threshold)
print("Values above 90th percentile:", outliers)

# Broadcasting: calculate each store's percentage contribution per day.
daily_totals = sales.sum(axis=1, keepdims=True)
percentage_share = np.divide(
    sales * 100, daily_totals,
    out=np.zeros_like(sales, dtype=float),
    where=daily_totals != 0
)
print("\nPercentage share for first 3 days:\n", percentage_share[:3])

# Demonstrate invalid values and replace them with column medians.
sales_float = sales.astype(float)
sales_float[0, 0] = np.nan
sales_float[5, 2] = np.nan
column_medians = np.nanmedian(sales_float, axis=0)
rows, cols = np.where(np.isnan(sales_float))
sales_float[rows, cols] = column_medians[cols]
print("\nColumn medians used:", column_medians)
print("Data after replacing invalid values:\n", sales_float)
