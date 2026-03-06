import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
data = pd.read_csv("sales_data.csv")

# Remove extra spaces in column names
data.columns = data.columns.str.strip()

# Show first 5 rows
print("First 5 rows of the dataset:")
print(data.head())

# --- Sales by Product Category ---
# Calculate total sales by category
sales_by_category = data.groupby("Category")["Sales"].sum()
print("\nTotal sales by category:")
print(sales_by_category)

# Create a bar chart
sales_by_category.plot(kind="bar", color="skyblue")
plt.title("Total Sales by Product Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()


# --- Sales by Region ---
# Calculate total sales by region
sales_by_region = data.groupby("Region")["Sales"].sum()
print("\nTotal sales by region:")
print(sales_by_region)

# Create a bar chart
sales_by_region.plot(kind="bar", color="lightgreen")
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.show()


# --- Monthly Sales Trend ---
# Convert 'Order Date' to datetime
data['Order Date'] = pd.to_datetime(data['Order Date'], dayfirst=True)

# Create a Year-Month column
data['Year-Month'] = data['Order Date'].dt.to_period('M')

# Calculate total sales per month
monthly_sales = data.groupby('Year-Month')['Sales'].sum()
print("\nTotal sales per month:")
print(monthly_sales)

# Create a line chart
monthly_sales.plot(kind='line', marker='o', color='purple')
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.show()

# Insight: Sales peak in November and December, indicating strong holiday season trends.
# Insight: Technology category generated the most revenue.
# Insight: West region has the highest sales.
# Insight: Sales peak in November and December, indicating strong holiday season trends.
