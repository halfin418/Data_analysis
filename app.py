import pandas as pd

# Read data
data = pd.read_csv("sales.csv")

print("Before Cleaning")
print(data)

# Fill missing values
data["Customer"] = data["Customer"].fillna("Unknown")

# Remove duplicates
data = data.drop_duplicates()

# Add total sales column
data["Total"] = data["Price"] * data["Quantity"]

# Save cleaned data
data.to_csv("cleaned_sales.csv", index=False)

# Create report
report = data.groupby("Product")["Total"].sum()

report.to_excel("report.xlsx")

print("Data Cleaning and Report Generation Completed")