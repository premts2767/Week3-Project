import pandas as pd
import os

# File name
csv_file = "sales_data.csv"

# Check if file exists
if not os.path.exists(csv_file):
    print("sales_data.csv file not found.")
    print("Make sure the CSV file is in the same folder as this script.")
    exit()

# Load dataset
print("Loading dataset...")

df = pd.read_csv(csv_file)

print("Dataset loaded successfully!")

# Display first 5 rows
print("\nFirst 5 rows of the dataset:")
print(df.head())

# Display shape
print("\nDataset shape:")
print(df.shape)

# Display column names
print("\nColumn names:")
print(df.columns.tolist())

# Display data types
print("\nData types:")
print(df.dtypes)

# Checking missing values
print("\nChecking missing values:")
missing_values = df.isnull().sum()
print(missing_values)

# Remove missing values
rows_before = len(df)

df = df.dropna()

rows_after = len(df)

removed_missing = rows_before - rows_after

print(f"\nRemoved {removed_missing} rows with missing values.")

# Check duplicate rows
duplicate_rows = df.duplicated().sum()

print(f"\nDuplicate rows found: {duplicate_rows}")

# Remove duplicates
df = df.drop_duplicates()

print("Duplicate rows removed.")

# Total clean rows
print(f"\nTotal rows after cleaning: {len(df)}")

# Sales analysis
print("\nPerforming sales analysis...")

# Total revenue
total_revenue = df["Total_Sales"].sum()

# Average sales
average_sales = df["Total_Sales"].mean()

# Highest sales
highest_sales = df["Total_Sales"].max()

# Lowest sales
lowest_sales = df["Total_Sales"].min()

# Total quantity sold
total_quantity = df["Quantity"].sum()

# Best-selling product
product_quantity = df.groupby("Product")["Quantity"].sum()

best_product = product_quantity.idxmax()

best_product_quantity = product_quantity.max()

# Highest revenue product
product_revenue = df.groupby("Product")["Total_Sales"].sum()

top_revenue_product = product_revenue.idxmax()

top_revenue_value = product_revenue.max()

# Display results
print("\nSales Analysis Results:")
print("-----------------------")

print(f"Total Revenue: ${total_revenue:,.2f}")

print(f"Average Sales: ${average_sales:,.2f}")

print(f"Highest Sale: ${highest_sales:,.2f}")

print(f"Lowest Sale: ${lowest_sales:,.2f}")

print(f"Total Quantity Sold: {total_quantity}")

print(f"\nBest Selling Product: {best_product}")

print(f"Units Sold: {best_product_quantity}")

print(f"\nTop Revenue Product: {top_revenue_product}")

print(f"Revenue Generated: ${top_revenue_value:,.2f}")

# Sales by region
print("\nSales by Region:")

region_sales = df.groupby("Region")["Total_Sales"].sum()

print(region_sales)

print("\nAnalysis completed.")