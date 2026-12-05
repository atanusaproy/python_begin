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