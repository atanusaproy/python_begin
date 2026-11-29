# Python list
numbers = [1, 2, 3, 4, 5]


# Numpy array
import numpy as np
numbers_np = np.array([1, 2, 3, 4, 5])

print(numbers)
print(numbers_np)

# type of numpy array
print(type(numbers_np))

# type of python list
print(type(numbers))

# Numpy array is more efficient than Python list
# Numpy array is more efficient than Python list

# asarray
numbers_np_asarray = np.asarray([1, 2, 3, 4, 10])

# difference between asarray and array
print(numbers_np_asarray)
print(numbers_np)

print(type(numbers_np_asarray))
print(type(numbers_np))

print(numbers_np_asarray + numbers_np)
print(numbers_np_asarray is numbers_np)