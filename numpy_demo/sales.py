import numpy as np

# Apple 
# Banana
# Orange

#We have a sales data for three fruits (Apple, Banana, Orange) over three days
# 1st day, 2nd day, 3rd day


# Prices for each fruit
# Apple: $1.5
# Banana: $0.75
# Orange: $2.0

raw_sales_data = [
    [3, 5, 2], # Apple
    [4, 1, 6], # Banana
    [2, 3, 4]  # Orange
]

raw_prices_data = [1.5, 0.75, 2.0] # Prices for Apple, Banana, Orange respectively

sales_data = np.array(raw_sales_data)
prices_data = np.array(raw_prices_data)

# Calculate total sales for each fruit over the three days

total_sales = np.sum(sales_data)
print(f"Total sales for all fruits over three days: {total_sales}")

total_sales_per_fruit = np.sum(sales_data, axis=1)

print(f"Total sales per fruit over three days: {total_sales_per_fruit}")

total_sales_per_day = np.sum(sales_data, axis=0)
print(f"Total sales per day: {total_sales_per_day}")

revenue_per_fruit = total_sales_per_fruit * prices_data
print(f"Revenue per fruit over three days: {revenue_per_fruit}")

# Apple revenue 10*1.5 = 15.0
# Banana revenue 11*0.75 = 8.25
# Orange revenue 9*2.0 = 18.0

totlal_revenue = np.sum(revenue_per_fruit)
print(f"Total revenue for all fruits over three days: {totlal_revenue}")



