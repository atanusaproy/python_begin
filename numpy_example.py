import numpy as np

# Array vs Python List

# Python List

products = ['apple', 'banana', 'cherry'] # This is a python list
demo = [1, "two", 3.0, True, False, None] # This is a python list, that can be mixed with different types
product_sales = [100, 200, 300]

result = [];
for qty in product_sales:
    result.append(qty * 1.1) # 10% tax
print(result) # [110.0, 220.0, 330.0]

# cost difference between result and product_sales


cost_difference = []
for i in range(len(result)):
    cost_difference.append(result[i] - product_sales[i])
print(cost_difference) # [10.0, 20.0, 30.0]


# Numpy Array


products = np.array(['apple', 'banana', 'cherry']) # This is a numpy array
product_sales = np.array([100, 200, 300]) # This is a numpy array

result = product_sales * 1.1 # 10% tax
print(result) # [110.0, 220.0, 330.0]

# cost difference between result and product_sales
cost_difference = np.subtract(result, product_sales)
print(cost_difference) # [10.0, 20.0, 30.0]

demo = np.array([1, "two", 3.0, True, False, None]) # Usully same(homogeneous) data type is used to create a numpy array

print(demo)
print(type(demo))