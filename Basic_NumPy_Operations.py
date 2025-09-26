# 1. Import NumPy:
import numpy as np

# 2. Create Arrays:
A = np.array([10, 20, 30, 40, 50])
B = np.array([5,4,3,2,1])

# 3. Perform Operations:
print(A + B)
print(A - B)
print(A * B)
print(A / B)

# 4. Apply NumPy Functions:

# o Find the mean, maximum, and minimum of array A
print(A.max())
print(A.mean())
print(A.sum())

# o Calculate the dot product of A and B.
print(np.dot(A, B))

# o Reshape array A into a 5x1 matrix.
print(A.reshape(5, 1))