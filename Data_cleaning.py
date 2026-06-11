
import pandas as pd
import matplotlib.pyplot as plt

file_path = "sales_data.csv"

df = pd.read_csv(file_path)

print("Original Dataset:")
print(df.head())

df = df.drop_duplicates()

numeric_cols = df.select_dtypes(include=['number']).columns

for col in numeric_cols:
    df[col] = df[col].fillna(df[col].mean())

text_cols = df.select_dtypes(include=['object']).columns

for col in text_cols:
    df[col] = df[col].fillna("Unknown")

for col in text_cols:
    df[col] = df[col].str.strip().str.title()

print("\nCleaned Dataset:")
print(df.head())

if 'Product' in df.columns and 'Sales' in df.columns:
    sales_summary = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)

    print("\nSales Summary:")
    print(sales_summary)

cleaned_file = "cleaned_sales_data.csv"
df.to_csv(cleaned_file, index=False)

print(f"\nCleaned data saved as: {cleaned_file}")


report = pd.DataFrame({
    "Total Rows": [len(df)],
    "Total Columns": [len(df.columns)],
    "Missing Values": [df.isnull().sum().sum()],
    "Duplicate Rows Removed": ["Yes"]
})

report_file = "report_summary.xlsx"

with pd.ExcelWriter(report_file, engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name='Cleaned_Data', index=False)
    report.to_excel(writer, sheet_name='Summary_Report', index=False)

print(f"Report generated: {report_file}")


if 'Product' in df.columns and 'Sales' in df.columns:

    plt.figure(figsize=(8, 5))
    sales_summary.plot(kind='bar')

    plt.title("Total Sales by Product")
    plt.xlabel("Product")
    plt.ylabel("Sales")

    plt.tight_layout()

    chart_file = "sales_chart.png"
    plt.savefig(chart_file)

    print(f"Chart saved as: {chart_file}")

    plt.show()

print("\nData Cleaning & Reporting Automation Completed Successfully!")
