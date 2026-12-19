import pandas as pd

# Dataset load karna
df = pd.read_csv("students.csv")

print("--- Dataset Before Handling Missing Values ---")
print(df)

# 1. Identify missing values using isnull() / isna()
print("\n--- Missing Values Check (True = Missing) ---")
print(df.isna())

# 2. Count missing values in each column
print("\n--- Missing Values Count per Column ---")
print(df.isnull().sum())

# 3. Remove rows containing missing values (dropna)
df_dropped = df.dropna()
print("\n--- Dataset After Removing Missing Rows (dropna) ---")
print(df_dropped)

# 4. Fill missing values using mean (fillna)
df_filled = df.copy()
df_filled["Marks"] = df_filled["Marks"].fillna(round(df_filled["Marks"].mean(), 1))
df_filled["Attendance"] = df_filled["Attendance"].fillna(round(df_filled["Attendance"].mean(), 1))

# 5. Display dataset after filling missing values
print("\n--- Dataset After Filling Missing Values with Mean (fillna) ---")
print(df_filled)

# 6. Brief explanation (for report & output)
print("\n--- Why Handling Missing Data is Important ---")
print("Missing data can cause errors in calculations, " \
"distort averages, and lead to wrong decisions in Data Analytics.")