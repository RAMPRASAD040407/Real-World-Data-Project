import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/retail_sales.csv")

# Display dataset
print("\nDataset Preview:")
print(df)

# Basic Information
print("\nDataset Info:")
print(df.info())

# Total Sales
total_sales = df["Total_Sales"].sum()
print("\nTotal Sales:", total_sales)

# Category-wise sales
category_sales = df.groupby("Category")["Total_Sales"].sum()

print("\nCategory Wise Sales:")
print(category_sales)

# Create bar chart
category_sales.plot(kind='bar')

plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")

# Save graph
plt.savefig("images/category_sales.png")

# Show graph
plt.show()