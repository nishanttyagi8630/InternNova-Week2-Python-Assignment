import numpy as np

# 1. Creating a 1D array with 10 numbers 
marks_1d = np.array([55, 62, 78, 84, 91, 47, 69, 73, 88, 95])

print("1D Array:")
print(marks_1d)

# 2. Checking shape, size, and data type of the 1D array
print("\n--- 1D Array Properties ---")
print("Shape:", marks_1d.shape)
print("Size:", marks_1d.size)
print("Data Type:", marks_1d.dtype)

# 3. Creating a 2D array (rows and columns)
scores_2d = np.array([
    [10, 20, 30, 40],
    [50, 60, 70, 80]
])

print("\n2D Array:")
print(scores_2d)
print("2D Array Shape:", scores_2d.shape)
print("2D Array Size:", scores_2d.size)
print("2D Array Data Type:", scores_2d.dtype)