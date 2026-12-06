# Online store, daily sales data with different products and their prices. We will use numpy and pandas to analyze the sales data.

import numpy as np

prices = np.array([500, 1200, 800])
quantities = np.array([10, 5, 8])

#Revenue for each product
revenue = prices * quantities
print(f"Revenue for each product: {revenue}")

# Total revenue for all products
total_revenue = np.sum(revenue)
print(f"Total revenue for all products: {total_revenue}")

# Minimum and maximum revenue
min_revenue = np.min(revenue)
print(f"Minimum revenue: {min_revenue}")

max_revenue = np.max(revenue)
print(f"Maximum revenue: {max_revenue}")

# Average revenue 
average_revenue = np.mean(revenue)
print(f"Average revenue: {average_revenue}")

# Find the product revenue that is above 5000
high_revenue_products = revenue[revenue > 5000]
print(f"Products with revenue above 5000: {high_revenue_products}")


# Discounted revenue for each product (10% discount)
discounted_revenue = revenue * 0.9
print(f"Discounted revenue for each product: {discounted_revenue}")



# Product table
import pandas as pd

# Dataframe is a 2D array with rows and columns
data = {
    "product": ["Laptop Bag", "Keyboard", "Mouse"],
    "price": [500, 1200, 800],
    "quantity": [10, 5, 8],
}

df = pd.DataFrame(data)
print("Product Table:")
print(df)

# Total revenue for all products using pandas

df["revenue"] = df["price"] * df["quantity"]
print("Product Table with Revenue:")
print(df)

# filter products with revenue above 5000
high_revenue_df = df[df["revenue"] > 5000]
print("Products with revenue above 5000:")
print(high_revenue_df)

# Sort 
sorted_df = df.sort_values(by="revenue", ascending=True)
print("Sorted Product Table by Revenue:")
print(sorted_df)

# Sorting the dataframe by price
sorted_df = df.sort_values(by="price", ascending=False)
print("Sorted Product Table by Price:")
print(sorted_df)

# Grouping
dataset = {
    "city":["Kolkata", "Mumbai", "Delhi", "Kolkata", "Mumbai", "Delhi", "Kolkata", "Mumbai", "Delhi", "Kolkata"],
    "product":["Laptop", "Keyboard", "Mouse", "Laptop", "Keyboard", "Mouse", "Laptop", "Keyboard", "Mouse", "Mouse"],
    "price":[500, 1200, 800, 500, 1200, 800, 500, 1200, 800, 100],
    "quantity":[10, 5, 8, 10, 5, 8, 10, 5, 8, 50],

}

df = pd.DataFrame(dataset)
print("Dataset:")
print(df)

df["year"] = [2025, 2025, 2025, 2026, 2026, 2026, 2027, 2027, 2027, 2027]
print("Dataset with Year:")
print(df)

# get revenue 
df["revenue"] = df["price"] * df["quantity"]
print("Dataset with Revenue:")

print(df)

# Grouping by city
revenue_by_city = df.groupby("city")["revenue"].sum()
print("Revenue by City:")
print(revenue_by_city)

# revenue by product, and city
revenue_by_product_and_city = df.groupby(["product", "city"])["revenue"].sum()
print("Revenue by Product and City:")
print(revenue_by_product_and_city)

# revenue by year
revenue_by_year = df.groupby(["year", "city", "product"])["revenue"].sum()
print("Revenue by Year:")
print(revenue_by_year)

# Aggregate revenue by year
aggregate_revenue_by_city = df.groupby(["city", "product"]).agg(
    total_revenue = ("revenue", "sum"),
    average_revenue = ("revenue", "mean"),
    total_quantity = ("quantity", "sum"),
)

print("Aggregate Revenue by City:")
print(aggregate_revenue_by_city)