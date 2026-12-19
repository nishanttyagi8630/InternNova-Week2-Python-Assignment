import pandas as pd

# Dataset load karna
df = pd.read_csv("students.csv")

# 1. Specific columns aur specific rows select karna
print("--- Specific Columns (Name, Department, Marks) ---")
print(df[["Name", "Department", "Marks"]])

print("\n--- Specific Rows (Index 1 to 4) ---")
print(df.iloc[1:5])

# 2. Single condition par filter (Marks > 80)
high_scorers = df[df["Marks"] > 80]
print("\n--- Students with Marks > 80 ---")
print(high_scorers)

# 3. Multiple conditions par filter (CSE department AND Marks > 80)
cse_toppers = df[(df["Department"] == "CSE") & (df["Marks"] > 80)]
print("\n--- CSE Students with Marks > 80 ---")
print(cse_toppers)

# 4. Sorting data (Ascending and Descending)
sorted_asc = df.sort_values(by="Marks", ascending=True)
print("\n--- Sorted by Marks (Ascending) ---")
print(sorted_asc[["Name", "Department", "Marks"]])

sorted_desc = df.sort_values(by="Marks", ascending=False)
print("\n--- Sorted by Marks (Descending) ---")
print(sorted_desc[["Name", "Department", "Marks"]])