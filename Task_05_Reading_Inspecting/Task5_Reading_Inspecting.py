import pandas as pd

# 1. Reading the CSV dataset
df = pd.read_csv("students.csv")

# 2. Display first 5 rows and last 5 rows
print("--- First 5 Rows (head) ---")
print(df.head())

print("\n--- Last 5 Rows (tail) ---")
print(df.tail())

# 3. Check number of rows and columns
print("\n--- Dataset Shape (Rows, Columns) ---")
print("Rows:", df.shape[0], "| Columns:", df.shape[1])

# 4. Display column names and data types
print("\n--- Column Data Types (dtypes) ---")
print(df.dtypes)

# 5. Use info() and describe() to understand the dataset
print("\n--- Dataset Info ---")
df.info()

print("\n--- Statistical Summary (describe) ---")
print(df.describe())
