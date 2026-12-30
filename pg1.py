
import numpy as np
import pandas as pd

# List
a = [1, 2, 3, 4, 5]
print("Original List:", a)
a.append(6)
print("Appended List:", a)
a.remove(3)
print("List after removal:", a)

# Dictionary
d = {'name': 'Alice', 'age': 30, 'city': 'New York'}
print("\nDictionary:", d)
print("Name:", d['name'])
print("Age:", d.get('age'))
d['profession'] = 'Engineer'
print("Updated Dictionary:", d)

# Loops
print("\nLoop through numbers 0 to 4:")
for i in range(5):
    print(i)

print("\nWhile loop counting down from 5:")
count = 5
while count > 0:
    print(count)
    count -= 1

# Function
def add_numbers(a, b):
    return a + b

print("\nSum of 5 and 3:", add_numbers(5, 3))
print("Sum of 10 and 20:", add_numbers(10, 20))

# Pandas
data = pd.DataFrame({
    'A': [1, 2, 3, 4],
    'B': [5, 6, 7, 8],
    'C': [9, 10, 11, 12]
})
print("\nDataFrame:\n", data)
print("\nDescriptive Statistics:\n", data.describe())
data['D'] = data['A'] + data['B']
print("\nDataFrame with new column D:\n", data)

# NumPy
arr = np.array([1, 2, 3, 4, 5])
print("\nNumPy Array:", arr)
print("Mean:", np.mean(arr))
print("Sum:", np.sum(arr))
print("Standard Deviation:", np.std(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

print("Reshaped Array (1x5):\n", arr.reshape(1, 5))
print("Array squared:\n", np.square(arr))

import numpy as np
import pandas as pd

# List
a = [1, 2, 3, 4, 5]
print("Original List:", a)
a.append(6)
print("Appended List:", a)
a.remove(3)
print("List after removal:", a)

# Dictionary
d = {'name': 'Alice', 'age': 30, 'city': 'New York'}
print("\nDictionary:", d)
print("Name:", d['name'])
print("Age:", d.get('age'))
d['profession'] = 'Engineer'
print("Updated Dictionary:", d)

# Loops
print("\nLoop through numbers 0 to 4:")
for i in range(5):
    print(i)

print("\nWhile loop counting down from 5:")
count = 5
while count > 0:
    print(count)
    count -= 1

# Function
def add_numbers(a, b):
    return a + b

print("\nSum of 5 and 3:", add_numbers(5, 3))
print("Sum of 10 and 20:", add_numbers(10, 20))

# Pandas
data = pd.DataFrame({
    'A': [1, 2, 3, 4],
    'B': [5, 6, 7, 8],
    'C': [9, 10, 11, 12]
})
print("\nDataFrame:\n", data)
print("\nDescriptive Statistics:\n", data.describe())
data['D'] = data['A'] + data['B']
print("\nDataFrame with new column D:\n", data)

# NumPy
arr = np.array([1, 2, 3, 4, 5])
print("\nNumPy Array:", arr)
print("Mean:", np.mean(arr))
print("Sum:", np.sum(arr))
print("Standard Deviation:", np.std(arr))
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

print("Reshaped Array (1x5):\n", arr.reshape(1, 5))
print("Array squared:\n", np.square(arr))
