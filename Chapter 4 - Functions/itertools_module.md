# Python `itertools` Module: Memory-Efficient Iterator Algebra

The **`itertools`** standard library module is a toolbox of fast, C-implemented iterator building blocks inspired by functional languages. Every function yields items **lazily** on demand instead of allocating giant lists in RAM.

---

## 1. Definition

- **`itertools`:** Python's built-in library providing composable iterator functions divided into three categories:
  1. **Infinite Iterators:** `count()`, `cycle()`, `repeat()`
  2. **Terminating / Data Pipeline Iterators:** `chain()`, `islice()`, `accumulate()`, `zip_longest()`, `compress()`, `groupby()`
  3. **Combinatoric Iterators:** `product()`, `permutations()`, `combinations()`, `combinations_with_replacement()`

---

## 2. Why Use `itertools`?

- **Zero Extra Memory:** `itertools.chain(a, b)` iterates across millions of elements using constant memory rather than copying `a + b`.
- **Cleaner Loops:** `itertools.product(sizes, colors)` eliminates deeply nested `for` loops.
- **C-Speed Combinatorics & Prefix Sums:** Running balances (`accumulate`) and subsets (`combinations`) execute cleanly in 1 line.

---

## 3. Core Functions Quick Reference

| Function | Purpose | Example Output |
|---|---|---|
| `count(start, step)` | Infinite counter | `10, 12, 14, ...` |
| `cycle(seq)` | Repeats `seq` endlessly | `'A', 'B', 'A', 'B', ...` |
| `islice(it, stop)` | Slice an iterator lazily | First `n` elements |
| `chain(a, b)` | Glue iterables end-to-end | `[1, 2]` + `[3, 4]` -> `1, 2, 3, 4` |
| `accumulate(seq)` | Running totals / prefix reductions | `[1, 3, 6, 10]` |
| `zip_longest(a, b, fillvalue=...)` | Zip until longest ends | Pads shorter sequence |
| `product(a, b)` | Nested loop Cartesian pairs | `(x, y)` for all pairs |
| `permutations(seq, r)` | Ordered arrangements | Order matters |
| `combinations(seq, r)` | Unordered subsets | Order does NOT matter |
| `groupby(seq, key)` | Group consecutive items sharing `key` | Sort input by `key` first! |

---

## 4. Practical Examples

### Example 1: Replacing Nested Loops with `product()`
```python
import itertools

for size, color in itertools.product(["M", "L"], ["Black", "Blue"]):
    print(f"{size}-{color}")
```

### Example 2: Running Prefix Sums & Grouping
```python
import itertools

tx = [1000, -250, 500]
print(list(itertools.accumulate(tx)))  # [1000, 750, 1250]

words = sorted(["apple", "ant", "ball", "bat"])
for letter, grp in itertools.groupby(words, key=lambda w: w[0]):
    print(letter, list(grp))
```

---

## 5. Expected Output (`itertools_module.py`)

```text
======================================================================
  1. INFINITE ITERATORS: COUNT, CYCLE, REPEAT + ISLICE
======================================================================
count(100, 2) first 5  : [100, 102, 104, 106, 108]
cycle() 7-day schedule : ['Morning', 'Evening', 'Night', 'Morning', 'Evening', 'Night', 'Morning']
repeat('PENDING', 4)   : ['PENDING', 'PENDING', 'PENDING', 'PENDING']
...
======================================================================
  5. GROUPING RECORDS WITH GROUPBY() (SORT FIRST!)
======================================================================
  Department CSE: ['Alok', 'Ravi']
  Department ECE: ['Priya', 'Nisha']
```

---

## 6. Explanation of Key Mechanics

1. **The `groupby()` Sorting Gotcha:**
   Unlike SQL `GROUP BY`, `itertools.groupby()` only collapses **adjacent/consecutive** items with the same key (`['A', 'B', 'A']` produces 3 groups, not 2!). Always `sorted(..., key=...)` first if you want all matching keys combined.
2. **Single-Pass Iterator Exhaustion:**
   `groupby` sub-iterators share the underlying iterator stream. Convert each group immediately (`list(group)`) inside the loop rather than saving group iterators for later.
3. **`combinations` vs `permutations`:**
   For `['A', 'B', 'C']` choosing `2`: `permutations` gives 6 pairs (`('A','B')` and `('B','A')` both included); `combinations` gives 3 unordered pairs (`('A','B')`, `('A','C')`, `('B','C')`).

---

## 7. Important Points & Best Practices

1. **Always wrap infinite iterators (`count`, `cycle`) in `islice` or a loop with `break`** — never pass them directly to `list()`.
2. **Use `itertools.chain.from_iterable(nested)`** instead of `sum(nested, [])` (which is $O(n^2)$ slow!).
3. **Always sort before `groupby()`** unless your data is already grouped sequentially.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `list(itertools.count())` | Infinite loop / out-of-memory crash | Use `islice(count(), n)` |
| Calling `groupby()` on unsorted data | Splits identical keys into multiple groups | Call `sorted(data, key=k)` first |
| Trying `gen[2:5]` on an iterator | `TypeError: 'itertools.chain' object is not subscriptable` | Use `itertools.islice(gen, 2, 5)` |
| Using `sum(list_of_lists, [])` to flatten | Quadratic $O(n^2)$ copying | Use `list(itertools.chain.from_iterable(...))` |

---

## 9. Quick Revision Notes

```python
import itertools as it

list(it.islice(it.count(1), 5))               # [1, 2, 3, 4, 5]
list(it.combinations([1, 2, 3], 2))           # [(1, 2), (1, 3), (2, 3)]
list(it.chain([1, 2], [3, 4]))                # [1, 2, 3, 4]
list(it.accumulate([2, 4, 6]))                # [2, 6, 12]
```

---

## 10. Practice Questions & Answers

### Q1: Why must data usually be sorted before calling `itertools.groupby()`?
**Answer:** `groupby()` only groups **consecutive** elements sharing the same key, so unsorted scattered occurrences create separate groups.

### Q2: How do you safely take the first 10 items from an infinite generator or `itertools.count()`?
**Answer:** Use `list(itertools.islice(iterator, 10))`.

### Q3: What is the difference between `itertools.permutations(items, 2)` and `itertools.combinations(items, 2)`?
**Answer:** `permutations` treats order as distinct (`(1, 2)` and `(2, 1)` are both yielded), while `combinations` yields unique unordered pairs (`(1, 2)` only).

### Q4: How do you zip two lists `[1, 2, 3]` and `['a']` without dropping `2` and `3`?
**Answer:** Use `itertools.zip_longest([1, 2, 3], ['a'], fillvalue=None)`.

### Q5: Write a 1-line expression using `itertools` to flatten `[[1, 2], [3, 4], [5, 6]]`.
```python
import itertools
flat = list(itertools.chain.from_iterable([[1, 2], [3, 4], [5, 6]]))
```
