"""
Chapter 8 - NumPy: Array Operations, Broadcasting, Masking & Aggregations
=========================================================================
Demonstrates core numerical operations that make NumPy fast and expressive:
1. Element-wise Vectorized Arithmetic (+, -, *, /, **, %)
2. Broadcasting Rules (Scalar + 1D, 2D + 1D row/column broadcasting)
3. Universal Functions / ufuncs (np.sqrt, np.exp, np.log, np.abs)
4. Indexing, Slicing & Views vs Copies (.copy())
5. Boolean Masking & Conditional Selection (np.where)
6. Statistical Aggregations (sum, mean, std, min, max, argmax, axis=0/1)
7. Matrix Multiplication (@ / np.dot) & Transpose (.T)
8. Practical Example: Student Marks Normalization & Grade Analytics

Author: Alok Choudhary
Repository: python-learning-journey
"""

import numpy as np


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Element-wise Vectorized Arithmetic
# ----------------------------------------------------------------------
section("1. Element-wise Vectorized Arithmetic")

a = np.array([10, 20, 30, 40])
b = np.array([1, 2, 3, 4])

print(f"a      : {a}")
print(f"b      : {b}")
print(f"a + b  : {a + b}")
print(f"a * b  : {a * b}")
print(f"a / b  : {a / b}")
print(f"b ** 2 : {b ** 2}")


# ----------------------------------------------------------------------
# 2. Broadcasting Across Different Shapes
# ----------------------------------------------------------------------
section("2. NumPy Broadcasting")

# Scalar broadcast across array
prices = np.array([100.0, 250.0, 400.0])
discounted = prices * 0.90  # 10% off broadcasted to all elements
print(f"Original prices   : {prices}")
print(f"After 10% discount: {discounted}")

# 2D matrix + 1D row vector broadcast
matrix = np.array([[10, 20, 30], [40, 50, 60]])
bonus = np.array([1, 2, 3])  # Shape (3,) -> broadcasts across rows of (2, 3)
print(f"\n2D Matrix:\n{matrix}")
print(f"Matrix + [1, 2, 3] (broadcasted per row):\n{matrix + bonus}")


# ----------------------------------------------------------------------
# 3. Universal Functions (ufuncs)
# ----------------------------------------------------------------------
section("3. Universal Functions (ufuncs)")

vals = np.array([1, 4, 9, 16, 25])
print(f"Values     : {vals}")
print(f"np.sqrt()  : {np.sqrt(vals)}")
print(f"np.log2()  : {np.round(np.log2(vals), 3)}")

negatives = np.array([-12, 5, -8, 0, -3])
print(f"np.abs()   : {np.abs(negatives)}")


# ----------------------------------------------------------------------
# 4. Slicing Views vs Explicit Copies
# ----------------------------------------------------------------------
section("4. Slicing: Views vs .copy()")

original = np.array([10, 20, 30, 40, 50])
slice_view = original[1:4]  # Slice is a VIEW into original memory!
slice_view[0] = 999
print(f"After modifying slice_view[0] = 999 -> original: {original}")

# Safe copy prevents unintended mutation
safe_copy = original[1:4].copy()
safe_copy[0] = -1
print(f"After modifying safe_copy[0] = -1   -> original unchanged: {original}")


# ----------------------------------------------------------------------
# 5. Boolean Masking & np.where()
# ----------------------------------------------------------------------
section("5. Boolean Masking & np.where()")

scores = np.array([45, 78, 92, 35, 68, 88, 59])
passed_mask = scores >= 60

print(f"Scores       : {scores}")
print(f"Passed mask  : {passed_mask}")
print(f"Passing (>=60): {scores[passed_mask]}")
print(f"Labels       : {np.where(scores >= 60, 'PASS', 'FAIL')}")


# ----------------------------------------------------------------------
# 6. Axis-Based Statistical Aggregations
# ----------------------------------------------------------------------
section("6. Axis Aggregations (axis=0 Columns, axis=1 Rows)")

# 3 Students x 4 Subjects marks
marks = np.array([
    [85, 90, 78, 92],  # Student 0
    [70, 65, 80, 75],  # Student 1
    [95, 98, 92, 96],  # Student 2
])

print(f"Marks Matrix (3 students x 4 subjects):\n{marks}")
print(f"Overall Mean        : {marks.mean():.2f}")
print(f"Overall Max         : {marks.max()} (flat index: {marks.argmax()})")
print(f"Subject Means (axis=0): {marks.mean(axis=0)}")
print(f"Student Means (axis=1): {marks.mean(axis=1)}")
print(f"Std Deviation       : {marks.std():.2f}")


# ----------------------------------------------------------------------
# 7. Matrix Multiplication & Transpose
# ----------------------------------------------------------------------
section("7. Matrix Multiplication (@) & Transpose (.T)")

m1 = np.array([[1, 2], [3, 4]])
m2 = np.array([[5, 6], [7, 8]])

print(f"Element-wise (m1 * m2):\n{m1 * m2}")
print(f"Matrix product (m1 @ m2):\n{m1 @ m2}")
print(f"Transpose of marks (4x3):\n{marks.T}")

print("\nAll NumPy Operations demonstrations executed successfully!")
