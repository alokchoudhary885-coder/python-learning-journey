"""
Chapter 8 - NumPy: Reshaping, Flattening, Stacking & Splitting
==============================================================
Demonstrates structural array transformations in NumPy:
1. reshape() & Auto-Dimension (-1)
2. flatten() (Copy) vs ravel() (View)
3. Adding/Removing Axes: np.newaxis / np.expand_dims & np.squeeze()
4. Combining Arrays: np.vstack, np.hstack, np.concatenate
5. Splitting Arrays: np.split, np.hsplit, np.vsplit
6. Sorting & Deduplication: np.sort, np.argsort, np.unique(return_counts=True)

Author: Alok Choudhary
Repository: python-learning-journey
"""

import numpy as np


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Reshaping & Auto-Dimension (-1)
# ----------------------------------------------------------------------
section("1. reshape() & Automatic Dimension Inference (-1)")

raw = np.arange(1, 13)
grid_3x4 = raw.reshape(3, 4)
# Using -1 tells NumPy to calculate that dimension automatically (12 / 2 = 6)
grid_auto = raw.reshape(2, -1)

print(f"Original 1D shape (12,) : {raw}")
print(f"Reshaped (3, 4):\n{grid_3x4}")
print(f"Reshaped (2, -1) -> {grid_auto.shape}:\n{grid_auto}")


# ----------------------------------------------------------------------
# 2. flatten() (Safe Copy) vs ravel() (Memory-Efficient View)
# ----------------------------------------------------------------------
section("2. flatten() vs ravel()")

mat = np.array([[10, 20], [30, 40]])
flat_copy = mat.flatten()
flat_view = mat.ravel()

flat_copy[0] = 999
print(f"After modifying flatten()[0] = 999 -> original mat:\n{mat}")

flat_view[0] = 777
print(f"After modifying ravel()[0]   = 777 -> original mat mutated:\n{mat}")


# ----------------------------------------------------------------------
# 3. Dimension Expansion & Squeezing
# ----------------------------------------------------------------------
section("3. np.newaxis / np.expand_dims & np.squeeze()")

vec = np.array([1, 2, 3])
row_vec = vec[np.newaxis, :]  # Shape (1, 3)
col_vec = vec[:, np.newaxis]  # Shape (3, 1)
print(f"1D vec shape   : {vec.shape}")
print(f"Row vec shape  : {row_vec.shape} -> {row_vec}")
print(f"Col vec shape  : {col_vec.shape}:\n{col_vec}")
print(f"Squeezed back  : {np.squeeze(row_vec).shape}")


# ----------------------------------------------------------------------
# 4. Combining Arrays: vstack, hstack & concatenate
# ----------------------------------------------------------------------
section("4. Combining Arrays (vstack, hstack, concatenate)")

top = np.array([[1, 2], [3, 4]])
bottom = np.array([[5, 6], [7, 8]])

print(f"vstack (vertical, axis=0):\n{np.vstack((top, bottom))}")
print(f"hstack (horizontal, axis=1):\n{np.hstack((top, bottom))}")


# ----------------------------------------------------------------------
# 5. Splitting Arrays: split, vsplit & hsplit
# ----------------------------------------------------------------------
section("5. Splitting Arrays")

data = np.arange(10, 70, 10)  # [10, 20, 30, 40, 50, 60]
chunks = np.split(data, 3)
print(f"Split {data} into 3 equal chunks: {[c.tolist() for c in chunks]}")

wide_matrix = np.arange(1, 9).reshape(2, 4)
left_half, right_half = np.hsplit(wide_matrix, 2)
print(f"\nOriginal (2, 4):\n{wide_matrix}")
print(f"hsplit left (2, 2):\n{left_half}")
print(f"hsplit right (2, 2):\n{right_half}")


# ----------------------------------------------------------------------
# 6. Sorting, Indices (argsort) & Unique Counts
# ----------------------------------------------------------------------
section("6. np.sort, np.argsort & np.unique")

names = np.array(["Ravi", "Alok", "Priya", "Nisha"])
scores = np.array([72, 95, 88, 91])

order = np.argsort(scores)[::-1]  # Descending indices
print(f"Leaderboard (sorted via argsort):")
for rank, idx in enumerate(order, start=1):
    print(f"  #{rank}: {names[idx]:<6} -> {scores[idx]}")

votes = np.array(["Python", "NumPy", "Python", "SQL", "Python", "NumPy"])
labels, counts = np.unique(votes, return_counts=True)
print(f"\nUnique counts: {dict(zip(labels.tolist(), counts.tolist()))}")

print("\nAll NumPy Reshaping & Splitting demonstrations executed successfully!")
