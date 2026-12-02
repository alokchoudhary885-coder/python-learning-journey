# NumPy Operations, Broadcasting, Boolean Masking & Aggregations

After creating arrays in NumPy, the real power comes from **vectorized arithmetic**, **broadcasting**, **boolean filtering**, and **fast axis-based statistical aggregations** — all running in compiled C without slow Python `for` loops.

---

## 1. Definition

- **Vectorization:** Performing element-wise mathematical operations directly on entire arrays (`a + b`, `prices * 0.9`) rather than looping element by element.
- **Broadcasting:** NumPy's automatic mechanism for performing arithmetic between arrays of different (but compatible) shapes.
- **Boolean Masking:** Filtering arrays using a boolean condition array (`arr[arr >= 60]`).

---

## 2. Why Vectorization & Broadcasting Matter

- **Speed (10x–100x faster):** Loops happen in optimized C/SIMD code instead of Python interpreter overhead.
- **Concise Code:** `marks.mean(axis=1)` computes every student's average in one line instead of nested loops.
- **Memory Efficiency:** Broadcasting stretches virtual dimensions without physically duplicating data in RAM.

---

## 3. Core Syntax & Operations Reference

| Operation | Example | Purpose |
|---|---|---|
| Element-wise math | `a + b`, `a * 2`, `a ** 2` | Fast vectorized calculations |
| Universal functions | `np.sqrt(a)`, `np.abs(a)`, `np.log2(a)` | Element-wise math functions |
| Boolean filter | `scores[scores >= 60]` | Extract matching elements |
| Conditional pick | `np.where(cond, x, y)` | Vectorized ternary if-else |
| Aggregations | `arr.sum()`, `arr.mean()`, `arr.std()` | Summary statistics |
| Axis aggregation | `axis=0` (down columns), `axis=1` (across rows) | Row/column summaries |
| Matrix product | `m1 @ m2` or `np.dot(m1, m2)` | Linear algebra multiplication |
| Transpose | `arr.T` | Swap rows and columns |

---

## 4. Practical Examples

### Example 1: Broadcasting Row Bonus Across a 2D Matrix
```python
import numpy as np

matrix = np.array([[10, 20, 30], [40, 50, 60]])  # Shape (2, 3)
bonus = np.array([1, 2, 3])                      # Shape (3,)
print(matrix + bonus)
# [[11 22 33]
#  [41 52 63]]
```

### Example 2: Boolean Masking & `np.where`
```python
scores = np.array([45, 78, 92, 35, 68])
passed = scores[scores >= 60]              # [78 92 68]
labels = np.where(scores >= 60, "PASS", "FAIL")
```

---

## 5. Expected Output (`numpy_operations.py`)

```text
======================================================================
  1. ELEMENT-WISE VECTORIZED ARITHMETIC
======================================================================
a      : [10 20 30 40]
b      : [1 2 3 4]
a + b  : [11 22 33 44]
a * b  : [ 10  40  90 160]
a / b  : [10. 10. 10. 10.]
b ** 2 : [ 1  4  9 16]
...
======================================================================
  6. AXIS AGGREGATIONS (AXIS=0 COLUMNS, AXIS=1 ROWS)
======================================================================
Overall Mean        : 85.50
Overall Max         : 98 (flat index: 9)
Subject Means (axis=0): [83.33333333 84.33333333 83.33333333 87.66666667]
Student Means (axis=1): [86.25 72.5  95.25]
Std Deviation       : 10.75
```

---

## 6. Explanation of Key Mechanics

1. **Broadcasting Rules (Right-to-Left Comparison):**
   Two dimensions are compatible when:
   - They are **equal**, OR
   - One of them is **`1`** (or missing, padded with `1` on the left).
   Example: `(2, 3)` + `(3,)` -> `(3,)` becomes `(1, 3)`, stretches to `(2, 3)` cleanly. `(2, 3)` + `(2,)` raises `ValueError: operands could not be broadcast together`!
2. **Slicing Creates Views, NOT Copies!**
   Unlike Python `list` slicing (`lst[1:3]` returns a new list), NumPy slicing (`arr[1:3]`) returns a **view** pointing to the exact same underlying buffer. Modifying the slice mutates the original array unless `.copy()` is called explicitly.
3. **`*` vs `@` on 2D Matrices:**
   `A * B` performs element-wise multiplication; `A @ B` performs true linear-algebra matrix multiplication.

---

## 7. Important Points & Best Practices

1. **Remember `axis=0` collapses rows (gives per-column stats)** and **`axis=1` collapses columns (gives per-row stats)**.
2. **Use `.copy()` when slicing** if you plan to modify the slice independently of the source array.
3. **Avoid combining boolean conditions with Python `and`/`or`:** Use bitwise `&`, `|`, `~` with parentheses, e.g., `arr[(arr >= 50) & (arr <= 90)]`.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `arr[arr > 10 and arr < 20]` | Raises `ValueError` (ambiguous truth value) | Use `arr[(arr > 10) & (arr < 20)]` |
| Assuming `sub = arr[1:4]` is independent | Mutating `sub` changes `arr` | Use `sub = arr[1:4].copy()` |
| Mixing `*` and `@` for matrices | `*` multiplies element-wise, not dot product | Use `A @ B` for matrix multiplication |
| Wrong `axis` in `.mean()` | Confuses row averages vs column averages | `axis=0` = down rows (per col); `axis=1` = across cols (per row) |

---

## 9. Quick Revision Notes

```python
import numpy as np

arr = np.array([[10, 20, 30], [40, 50, 60]])
arr.mean(axis=0)          # Column means: [25., 35., 45.]
arr.mean(axis=1)          # Row means:    [20., 50.]
arr[arr > 25]             # Boolean mask: [30, 40, 50, 60]
np.where(arr > 25, 1, 0)  # Conditional mask
sub = arr[:, 1:].copy()   # Independent copy
```

---

## 10. Practice Questions & Answers

### Q1: What happens when you execute `sub = arr[1:3]; sub[0] = 99` on a NumPy array?
**Answer:** Because NumPy slices return **views** sharing memory with `arr`, `arr[1]` also changes to `99`. Use `.copy()` to avoid mutating the original array.

### Q2: How do you filter values strictly between `20` and `50` in a NumPy array `x`?
**Answer:** `x[(x > 20) & (x < 50)]` — always use `&` and wrap each condition in parentheses.

### Q3: Given a `(4, 3)` array representing 4 students and 3 exams, which `axis` computes each student's average?
**Answer:** `axis=1` computes the average across the 3 exam columns for each of the 4 students.

### Q4: Can you add an array of shape `(3, 4)` and `(4,)`? What about `(3, 4)` and `(3,)`?
**Answer:** `(3, 4)` + `(4,)` works (`(4,)` broadcasts as `(1, 4)`). `(3, 4)` + `(3,)` fails unless reshaped to `(3, 1)` (e.g., `b[:, np.newaxis]`).

### Q5: Write a 3-line NumPy snippet to normalize an array `x` to zero mean and unit variance (Z-score).
```python
import numpy as np
x = np.array([10.0, 20.0, 30.0, 40.0])
z = (x - x.mean()) / x.std()
print(np.round(z, 3))
```
