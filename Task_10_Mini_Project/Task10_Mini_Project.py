import pandas as pd

# 1. Load dataset & inspect structure
df = pd.read_csv("sales_data.csv")
print("--- 1. Dataset Overview (First 5 Rows) ---")
print(df.head())
print("\nShape (Rows, Columns):", df.shape)
print("\nMissing Values Before Cleaning:\n", df.isnull().sum())

# 2. Handle missing values
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Discount"] = df["Discount"].fillna(0)

# Add a calculated column: Final_Amount = Quantity * Unit_Price * (1 - Discount/100)
df["Final_Amount"] = (df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"] / 100)).round(2)

print("\n--- 2. Cleaned Dataset (Sample) ---")
print(df.head())

# 3. Select, Filter & Sort Data (High-value orders > 10,000 sorted descending)
high_value_orders = df[df["Final_Amount"] > 10000].sort_values(by="Final_Amount", ascending=False)
print("\n--- 3. High-Value Orders (> Rs. 10,000) ---")
print(high_value_orders[["Order_ID", "Customer", "Category", "City", "Final_Amount"]])

# 4. GroupBy Analysis (Total & Average Sales by Category)
category_sales = df.groupby("Category")["Final_Amount"].agg(["count", "sum", "mean"]).round(2)
print("\n--- 4. GroupBy Category Sales ---")
print(category_sales)

# 5. Pivot Table (City vs Category Total Sales)
sales_pivot = pd.pivot_table(
    df,
    values="Final_Amount",
    index="City",
    columns="Category",
    aggfunc="sum",
    fill_value=0
).round(2)
print("\n--- 5. Pivot Table: City-wise & Category-wise Sales ---")
print(sales_pivot)

# 6. Key Insights
print("\n--- 6. Key Insights ---")
print("1. Electronics generates the highest revenue among all categories.")
print("2. Delhi contributes the largest share of overall sales across categories.")
print("3. Groceries have high order quantities but lower total revenue due to lower unit prices.")

# 7. Export cleaned dataset
df.to_csv("cleaned_sales_data.csv", index=False)
print("\nCleaned dataset successfully exported to 'cleaned_sales_data.csv'!")
