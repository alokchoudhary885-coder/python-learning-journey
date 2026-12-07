# Python Sorting, Timsort & Custom Key Functions

Python uses **Timsort** (a hybrid of Merge Sort and Insertion Sort) — an adaptive, $O(n \log n)$ worst-case, **stable** sorting algorithm. Understanding `sorted()`, `.sort()`, and `key=` functions lets you sort dictionaries, objects, and multi-column datasets cleanly in one line.

---

## 1. Definition

- **`sorted(iterable, *, key=None, reverse=False)`:** Built-in function that accepts **any iterable** (`list`, `tuple`, `set`, `dict`, `str`) and returns a **new sorted list**.
- **`list.sort(*, key=None, reverse=False)`:** List method that sorts a `list` **in place** and returns `None`.
- **`key` Function:** A single-argument callable applied once to each item before comparisons (Decorate-Sort-Undecorate pattern).

---

## 2. `sorted()` vs `list.sort()` Comparison

| Feature | `sorted(iterable)` | `my_list.sort()` |
|---|---|---|
| Works on | Any iterable (`tuple`, `dict`, `set`, `str`, `list`) | Only `list` |
| Original modified? | **No** (returns a new `list`) | **Yes** (in-place mutation) |
| Return value | New sorted `list` | **`None`** |
| Extra memory | Allocates new list | Lower memory overhead |

---

## 3. Practical Patterns

### A. Case-Insensitive String Sorting
```python
names = ["apple", "Banana", "cherry"]
print(sorted(names, key=str.lower))  # ['apple', 'Banana', 'cherry']
```

### B. Multi-Column & Mixed Ascending/Descending
```python
# Highest score first (-score), tie-break alphabetically by name (+name)
leaderboard = sorted(students, key=lambda s: (-s["score"], s["name"]))
```

### C. Fast C-Level Key Extractors (`operator`)
```python
from operator import itemgetter, attrgetter

sorted(products, key=itemgetter(1))          # Faster than lambda p: p[1]
sorted(tasks, key=attrgetter("priority"))    # Faster than lambda t: t.priority
```

---

## 4. Expected Output (`sorting_and_key_functions.py`)

```text
======================================================================
  1. SORTED() VS LIST.SORT()
======================================================================
sorted(original)  : [3, 7, 12, 19, 42, 88]
original intact   : [42, 7, 19, 3, 88, 12]
After .sort(reverse=True) -> list: [88, 42, 19, 12, 7, 3], return value: None
sorted('python')  : ['h', 'n', 'o', 'p', 't', 'y']
...
Leaderboard (Highest score first, tie-break alphabetically):
  #1: Priya  (CSE) -> 95
  #2: Alok   (CSE) -> 92
  #3: Nisha  (ECE) -> 88
  #4: Ravi   (ECE) -> 88
```

---

## 5. Explanation of Key Mechanics

1. **Key Function Runs Once Per Element:**
   Unlike comparator functions in C/Java that execute on every pair comparison ($O(n \log n)$ calls), Python computes `key(item)` **once** per element ($O(n)$ calls) and sorts by those computed keys.
2. **Timsort Stability:**
   If two elements share the same sort key (`score = 88` for both `Nisha` and `Ravi`), Python guarantees their original relative order stays preserved. This lets you chain multi-pass sorts cleanly: sort secondary key first, then primary key.
3. **ASCII Uppercase Before Lowercase:**
   In Unicode/ASCII, `'Z'` (90) comes before `'a'` (97), so `sorted(["apple", "Banana"])` puts `"Banana"` first unless `key=str.lower` is specified.

---

## 6. Important Points & Best Practices

1. **Never write `x = my_list.sort()`** — `.sort()` returns `None`! Use `x = sorted(my_list)` or call `my_list.sort()` as its own statement.
2. **Use `key=str.lower`** when sorting human-readable text alphabetically.
3. **Prefer `operator.itemgetter` / `attrgetter`** over simple `lambda` extractors in performance-sensitive loops.
4. **Never pass `reverse=True` when negating numeric keys** unless you intend *both* keys to flip. Negating `(-s["score"], s["name"])` flips only the numeric field cleanly.

---

## 7. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `res = nums.sort()` | `res` becomes `None`! | Use `res = sorted(nums)` or omit assignment |
| `sorted([10, "2"])` | `TypeError: '<' not supported between 'str' and 'int'` | Convert uniformly or supply `key=int` |
| Sorting `dict` directly (`sorted(d)`) | Sorts **keys only**, dropping values | Use `sorted(d.items(), key=itemgetter(1))` |
| Forgetting `key=str.lower` | `"Zebra"` appears before `"ant"` | Pass `key=str.lower` |

---

## 8. Quick Revision Notes

- `sorted(seq)` -> new list; works on any iterable.
- `lst.sort()` -> mutates `lst` in-place, returns `None`.
- Time complexity: **$O(n \log n)$** (Timsort, stable).
- Sort dict by value descending: `sorted(d.items(), key=lambda kv: kv[1], reverse=True)`.

---

## 9. Practice Questions & Answers

### Q1: What does `nums = [3, 1, 2]; x = nums.sort(); print(x)` output?
**Answer:** `None`, because `list.sort()` modifies `nums` in-place and always returns `None`.

### Q2: Why does `sorted(["ant", "Zebra"])` return `['Zebra', 'ant']`?
**Answer:** Because uppercase ASCII letters (`65–90`) come before lowercase ASCII letters (`97–122`). Use `key=str.lower` for case-insensitive sorting.

### Q3: What does "sorting is stable" mean?
**Answer:** Items with equal sort keys retain their original relative order from before sorting.

### Q4: How do you sort a list of `(name, age)` tuples by age ascending, and by name alphabetically on ties?
**Answer:** `sorted(people, key=lambda p: (p[1], p[0]))`.

### Q5: Write a 1-line expression to sort a dictionary `scores = {"Ravi": 80, "Alok": 95, "Priya": 90}` by highest score first.
```python
sorted_scores = sorted(scores.items(), key=lambda item: item[1], reverse=True)
# [('Alok', 95), ('Priya', 90), ('Ravi', 80)]
```
