"""Develop a NumPy program to multiply a 5X3 matrix by a 3X2 matrix and create a product matrix, also print the product
matrix. Take input data from user."""

# Multiply 5x3 and 3x2 matrices using NumPy (user input)

import numpy as np

print("Enter elements for 5x3 matrix:")
A = []
for i in range(5):
    row = list(map(int, input().split()))
    A.append(row)

print("Enter elements for 3x2 matrix:")
B = []
for i in range(3):
    row = list(map(int, input().split()))
    B.append(row)

A = np.array(A)
B = np.array(B)

# Matrix multiplication
product = np.dot(A, B)

print("Product Matrix:\n", product)