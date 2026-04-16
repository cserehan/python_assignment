"""Perform the following operations using Numpy:
a) Construct a Python program using NumPy to generate a 4x4 identity matrix.
b) Develop a Python program to generate two 3x3 matrices filled with random integers (1 to 9), then perform matrix
addition and matrix multiplication."""

# NumPy Operations

import numpy as np

# a) 4x4 Identity Matrix
identity_matrix = np.eye(4)
print("4x4 Identity Matrix:\n", identity_matrix)

# b) Two 3x3 random matrices (1 to 9)
A = np.random.randint(1, 10, (3, 3))
B = np.random.randint(1, 10, (3, 3))

print("\nMatrix A:\n", A)
print("\nMatrix B:\n", B)

# Matrix Addition
addition = A + B
print("\nMatrix Addition:\n", addition)

# Matrix Multiplication
multiplication = np.dot(A, B)
print("\nMatrix Multiplication:\n", multiplication)