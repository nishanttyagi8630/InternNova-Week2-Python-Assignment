import pandas as pd

# Main student dataset load karna aur missing values fill karna
df_students = pd.read_csv("students.csv")
df_students["Marks"] = df_students["Marks"].fillna(round(df_students["Marks"].mean(), 1))
df_students["Attendance"] = df_students["Attendance"].fillna(round(df_students["Attendance"].mean(), 1))

# 1. MERGE: Do DataFrames ko common column 'Student_ID' par jodna
df_fees = pd.DataFrame({
    "Student_ID": list(range(101, 107)),
    "Scholarship": ["Yes", "Yes", "No", "Yes", "No", "Yes"],
    "City": ["Delhi", "Noida", "Lucknow", "Kanpur", "Agra", "Varanasi"]
})

merged_df = pd.merge(df_students, df_fees, on="Student_ID", how="inner")
print("--- 1. Merged DataFrame (on Student_ID) ---")
print(merged_df)

# 2. CONCATENATE: Do DataFrames ko upar-neeche (rows wise) jodna
new_students = pd.DataFrame({
    "Student_ID": list(range(113, 115)),
    "Name": ["Karan", "Meera"],
    "Department": ["IT", "ME"],
    "Age": list(range(21, 23)),
    "Marks": [84.0, 76.0],
    "Attendance": [91.0, 83.0]
})

concat_df = pd.concat([df_students, new_students], ignore_index=True)
print("\n--- 2. Concatenated DataFrame (Total Rows:", len(concat_df), ") ---")
print(concat_df.tail())

# 3. GROUPBY: Department ke hisaab se aggregate values nikalna
dept_summary = concat_df.groupby("Department")["Marks"].agg(["count", "sum", "mean", "min", "max"]).round(2)
print("\n--- 3. GroupBy Department (Marks Summary) ---")
print(dept_summary)

# 4. PIVOT TABLE: Department aur Age ke hisaab se average Marks & Attendance
pivot_df = pd.pivot_table(
    concat_df,
    values=["Marks", "Attendance"],
    index="Department",
    columns="Age",
    aggfunc="mean"
).round(1)

print("\n--- 4. Pivot Table (Average Marks & Attendance by Dept & Age) ---")
print(pivot_df)
