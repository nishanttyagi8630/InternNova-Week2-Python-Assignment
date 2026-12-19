import numpy as np

# Numerical dataset (e.g., weekly sales of two products in units)
sales_week1 = np.array([120, 150, 180, 210, 160])
sales_week2 = np.array([100, 130, 150, 190, 140])

print("Week 1 Sales:", sales_week1)
print("Week 2 Sales:", sales_week2)

# 1. Mathematical Operations
print("\n--- Mathematical Operations ---")
print("Addition (Total Sales):", sales_week1 + sales_week2)
print("Subtraction (Difference):", sales_week1 - sales_week2)
print("Multiplication:", sales_week1 * 2)
print("Division (Average of 2 weeks):", (sales_week1 + sales_week2) / 2)

# 2. Statistical Functions (on Week 1 Sales)
print("\n--- Statistical Functions (Week 1) ---")
print("Sum:", np.sum(sales_week1))
print("Mean:", np.mean(sales_week1))
print("Median:", np.median(sales_week1))
print("Minimum:", np.min(sales_week1))
print("Maximum:", np.max(sales_week1))
print("Standard Deviation:", round(np.std(sales_week1), 2))