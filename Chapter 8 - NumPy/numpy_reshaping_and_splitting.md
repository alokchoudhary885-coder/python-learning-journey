# NumPy Reshaping, Stacking, Splitting & Sorting

Preparing data for machine learning models and data pipelines constantly requires changing array shapes (`reshape`), combining datasets (`vstack`/`hstack`), splitting columns, and ranking values with `argsort`.

---

## 1. Definition

- **Reshaping:** Changing the dimensions (`shape`) of a NumPy array without changing its total element count (e.g., `(12,)` -> `(3, 4)`).
- **Stacking / Concatenation:** Joining two or more compatible arrays vertically (`vstack`), horizontally (`hstack`), or along a specified axis (`concatenate`).
- **Splitting:** Partitioning an array into multiple sub-arrays (`split`, `vsplit`, `hsplit`).

---

## 2. Why Structural Array Operations Matter

- **ML Model Input Compatibility:** Libraries like `scikit-learn` expect 2D feature matrices `(n_samples, n_features)`, so 1D arrays frequently need `arr.reshape(-1, 1)` or `arr[:, np.newaxis]`.
- **Zero-Copy Speed:** `reshape()` and `ravel()` return **views** whenever memory layout permits, avoiding expensive data copies.

---

## 3. Core Methods & Functions Reference

| Operation | Behavior | Returns View or Copy? |
|---|---|---|
| `arr.reshape(r, c)` / `-1` | Changes shape; `-1` auto-computes axis size | View (usually) |
| `arr.ravel()` | Flattens multi-D array to 1D | View (when contiguous) |
| `arr.flatten()` | Flattens multi-D array to 1D | **Always Copy** |
| `arr[:, np.newaxis]` | Promotes 1D `(n,)` to 2D column `(n, 1)` | View |
| `np.squeeze(arr)` | Removes dimensions of size `1` | View |
| `np.vstack((a, b))` | Stacks vertically (row-wise, `axis=0`) | Copy |
| `np.hstack((a, b))` | Stacks horizontally (column-wise, `axis=1`) | Copy |
| `np.hsplit(m, k)` / `vsplit` | Splits into `k` equal parts or at indices | Views |
| `np.argsort(arr)` | Returns indices that would sort `arr` | New index array |
| `np.unique(arr, return_counts=True)` | Sorted unique values & frequencies | New arrays |

---

## 4. Practical Examples

### Example 1: Using `-1` and `np.newaxis`
```python
import numpy as np

x = np.arange(1, 7)             # [1 2 3 4 5 6], shape (6,)
print(x.reshape(2, -1).shape)   # (2, 3)
print(x[:, np.newaxis].shape)   # (6, 1) column vector
```

### Example 2: Ranking Records with `np.argsort`
```python
names = np.array(["Ravi", "Alok", "Priya"])
marks = np.array([72, 95, 88])
top_idx = np.argsort(marks)[::-1]
print(names[top_idx])  # ['Alok' 'Priya' 'Ravi']
```

---

## 5. Expected Output (`numpy_reshaping_and_splitting.py`)

```text
======================================================================
  1. RESHAPE() & AUTOMATIC DIMENSION INFERENCE (-1)
======================================================================
Original 1D shape (12,) : [ 1  2  3  4  5  6  7  8  9 10 11 12]
Reshaped (3, 4):
[[ 1  2  3  4]
 [ 5  6  7  8]
 [ 9 10 11 12]]
Reshaped (2, -1) -> (2, 6):
[[ 1  2  3  4  5  6]
 [ 7  8  9 10 11 12]]
...
```

---

## 6. Explanation of Key Mechanics

1. **Product of Shape Dimensions Must Match `arr.size`:**
   A `(12,)` array can become `(3, 4)`, `(2, 6)`, `(2, 2, 3)`, or `(12, 1)`, but **not** `(3, 5)` (`3 * 5 = 15 != 12` raises `ValueError`).
2. **`flatten()` vs `ravel()`:**
   `flatten()` always allocates a fresh independent copy in memory. `ravel()` returns a memory view if possible — faster, but mutating `ravel()` output can mutate the parent matrix!
3. **`np.argsort()` for Paired Arrays:**
   Instead of sorting `scores` alone and losing which student owns each score, `idx = np.argsort(scores)` lets you reorder **both** `names[idx]` and `scores[idx]` together cleanly.

---

## 7. Important Points & Best Practices

1. **Use at most ONE `-1` per `reshape()` call:** Writing `arr.reshape(-1, -1)` is ambiguous and raises `ValueError`.
2. **Use `flatten()` when you need safe isolation**; use `ravel()` for fast read-only flattening.
3. **Verify matching dimensions before stacking:** `vstack` requires matching column counts; `hstack` requires matching row counts.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `np.arange(10).reshape(3, 4)` | `ValueError: cannot reshape array of size 10` | Match total elements (`reshape(2, 5)`) |
| `arr.reshape(-1, -1)` | `ValueError: can only specify one unknown dimension` | Supply one concrete axis: `reshape(2, -1)` |
| Passing `np.vstack(a, b)` instead of tuple | `TypeError: vstack() takes 1 positional argument` | Pass a tuple: `np.vstack((a, b))` |
| Assuming `ravel()` makes a copy | Modifying it mutates original matrix | Use `.flatten()` for an independent copy |

---

## 9. Quick Revision Notes

```python
import numpy as np

a = np.arange(6).reshape(2, -1)     # Auto-shape (2, 3)
a.flatten()                         # Safe 1D copy
a.ravel()                           # Fast 1D view
np.vstack((a, a))                   # Double rows -> (4, 3)
np.hstack((a, a))                   # Double cols -> (2, 6)
np.argsort(np.array([30, 10, 20]))  # array([1, 2, 0])
```

---

## 10. Practice Questions & Answers

### Q1: What is the difference between `arr.flatten()` and `arr.ravel()`?
**Answer:** `flatten()` always returns a new independent copy, whereas `ravel()` returns a memory view whenever possible (making it faster, though mutations affect the original array).

### Q2: How do you convert a 1D array `x` of shape `(5,)` into a 2D column vector `(5, 1)`?
**Answer:** Either `x.reshape(-1, 1)` or `x[:, np.newaxis]`.

### Q3: Why does `np.vstack(a, b)` raise a `TypeError`?
**Answer:** `np.vstack`, `np.hstack`, and `np.concatenate` take a **single sequence/tuple of arrays** as their first argument: `np.vstack((a, b))`.

### Q4: How do you split a 10-element 1D array into 2 equal halves?
**Answer:** `left, right = np.split(arr, 2)` (note: `np.split` requires equal-sized splits; use `np.array_split` for unequal sizes).

### Q5: Write a snippet using `np.argsort` to get the indices of the top 2 highest numbers in `arr = np.array([15, 82, 44, 91, 30])`.
```python
import numpy as np
arr = np.array([15, 82, 44, 91, 30])
top2_indices = np.argsort(arr)[-2:][::-1]
print(top2_indices)  # [3 1] -> values 91, 82
```
