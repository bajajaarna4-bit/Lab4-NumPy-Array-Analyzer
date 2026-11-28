
import numpy as np

# Read the number of elements
n = int(input())

# Read n space-separated integers
numbers = list(map(int, input().split()))

# Create NumPy array
arr = np.array(numbers)

# Display maximum, minimum and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

# Display elements at indices 1, 3, 5, ...
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

# Add 5 to every element using vectorization
new_arr = arr + 5

# Display updated array
print("Updated array:", new_arr)
