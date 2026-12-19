import pandas as pd

# 1. Creating a Pandas Series
subjects = pd.Series([85, 78, 92, 74, 88], index=["Math", "Science", "English", "History", "Computer"])
print("--- Pandas Series ---")
print(subjects)

# 2. Creating a DataFrame with student information
student_data = {
    "Roll_No":["101", "102", "103", "104", "105"],
    "Name": ["Aarav", "Priya", "Rohan", "Neha", "Kabir"],
    "Branch": ["CSE", "IT", "ECE", "CSE", "ME"],
    "Marks": [86, 91, 74, 82, 68]}

df = pd.DataFrame(student_data)
print("\n--- Original Student DataFrame ---")
print(df)
print("\nColumn Names:", list(df.columns))
print("Index:", df.index)

# 4. Adding a new column
df["Result"] = ["Pass" if m >= 75 else "Average" for m in df["Marks"]]

# 5. Displaying updated DataFrame
print("\n--- Updated DataFrame with New Column ---")
print(df)
