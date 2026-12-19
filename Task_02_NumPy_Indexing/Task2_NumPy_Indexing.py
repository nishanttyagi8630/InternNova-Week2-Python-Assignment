import numpy as np

# 1. 1D array for indexing and slicing
numbers = np.array([12, 25, 37, 44, 58, 63, 71, 89])
print("Original 1D Array:", numbers)

# Indexing (accessing specific elements)
print("First element (index 0):", numbers[0])
print("Fourth element (index 3):", numbers[3])
print("Last element (index -1):", numbers[-1])

# Slicing (extracting a portion: index 1 to 4)
print("Sliced portion (index 1 to 5):", numbers[1:5])

# 2. Creating a 2D array (3 rows, 3 columns)
matrix_2d = np.array([
    [40, 50, 60],
    [70, 80, 90]
])

print("\n2D Array:\n", matrix_2d)

# Accessing specific row and column
print("Second row:", matrix_2d[1])
print("Third column:", matrix_2d[:, 2])
print("Element at row 2, column 3:", matrix_2d[1, 2])

# 3. Reshaping an array (8 elements -> 2 rows x 4 columns)
reshaped_arr = numbers.reshape(2, 4)
print("\nReshaped Array (2x4):\n", reshaped_arr)