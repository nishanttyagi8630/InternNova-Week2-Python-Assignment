import pandas as pd

# Original dataset load karke clean karna
df = pd.read_csv("students.csv")
df["Marks"] = df["Marks"].fillna(round(df["Marks"].mean(), 1))
df["Attendance"] = df["Attendance"].fillna(round(df["Attendance"].mean(), 1))

# Ek useful column add karna (Performance Status)
df["Status"] = ["Excellent" if m >= 85 else ("Good" if m >= 70 else "Needs Improvement") for m in df["Marks"]]

# 1. Final processed DataFrame ko nayi CSV file mein export karna
output_file = "cleaned_students.csv"
df.to_csv(output_file, index=False)
print(f"Data successfully exported to '{output_file}'!")

# 2. Exported file ko wapas read karke verify karna
verified_df = pd.read_csv(output_file)
print("\n--- Verified Data from Exported CSV ---")
print(verified_df)
