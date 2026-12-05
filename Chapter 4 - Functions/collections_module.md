# Python `collections` Module: Specialized Container Datatypes

Python's built-in `list`, `tuple`, `set`, and `dict` handle general cases well, but the standard library **`collections`** module gives you faster, cleaner, purpose-built containers that remove boilerplate and solve real algorithmic bottlenecks.

---

## 1. Definition

The **`collections`** module provides specialized alternatives to Python's general-purpose built-in containers (`dict`, `list`, `tuple`):
- **`Counter`:** A `dict` subclass optimized for counting hashable objects.
- **`defaultdict`:** A `dict` subclass that calls a factory function to supply missing keys automatically.
- **`namedtuple`:** Factory function for creating tuple subclasses with named attributes.
- **`deque`:** Double-ended queue supporting $O(1)$ appends and pops from **both** ends.
- **`ChainMap`:** Groups multiple dictionaries together into a single, searchable layered view.

---

## 2. Why Use `collections` Instead of Plain `dict` / `list`?

- **Cleaner Code:** Replaces repetitive `if key not in d: d[key] = []` checks with a single `defaultdict(list)`.
- **Performance (`deque`):** Inserting/popping at index `0` of a standard Python `list` (`lst.pop(0)`) takes $O(n)$ time because every item shifts; `deque.popleft()` takes **$O(1)$** constant time.
- **Self-Documenting Records:** Accessing `book.title` via `namedtuple` is far clearer than guessing what `book[0]` means.

---

## 3. Core Tools Summary Table

| Class | Key Feature | Primary Methods / Params | Best Use Case |
|---|---|---|---|
| `Counter` | Counts occurrences; missing keys return `0` | `.most_common(k)`, `+`, `-` | Word frequency, voting, analytics |
| `defaultdict` | Auto-initializes missing keys via factory (`list`, `int`, `set`) | `defaultdict(list)` | Grouping records, adjacency lists |
| `namedtuple` | Immutable record with attribute + index access | `_replace()`, `_asdict()` | Lightweight data objects, coordinates |
| `deque` | Fast $O(1)$ push/pop on left & right; bounded history | `appendleft()`, `popleft()`, `maxlen` | BFS queues, sliding windows, undo stacks |
| `ChainMap` | Searches multiple dicts in priority order | `ChainMap(cli, env, defaults)` | Configuration overrides |

---

## 4. Practical Examples

### Example 1: Counting Words & Grouping Items
```python
from collections import Counter, defaultdict

words = ["python", "code", "python", "ai", "code", "python"]
counts = Counter(words)
print(counts.most_common(2))  # [('python', 3), ('code', 2)]

groups = defaultdict(list)
for dept, emp in [("CSE", "Alok"), ("ECE", "Priya"), ("CSE", "Ravi")]:
    groups[dept].append(emp)
print(dict(groups))  # {'CSE': ['Alok', 'Ravi'], 'ECE': ['Priya']}
```

### Example 2: Sliding Window with `deque(maxlen=3)`
```python
from collections import deque

history = deque(maxlen=3)
for page in ["A", "B", "C", "D"]:
    history.append(page)
print(list(history))  # ['B', 'C', 'D'] ('A' automatically evicted)
```

---

## 5. Expected Output (`collections_module.py`)

```text
======================================================================
  1. COUNTER - FREQUENCY COUNTING & TOP-K ELEMENTS
======================================================================
Skill counts       : Counter({'python': 4, 'sql': 2, 'numpy': 2, 'git': 1, 'oop': 1})
Top 2 most common  : [('python', 4), ('sql', 2)]
Count of 'java'    : 0 (missing keys return 0, no KeyError!)
Total daily orders : Counter({'coffee': 9, 'tea': 3, 'juice': 2})
...
Last 3 visited pages (maxlen=3): ['chapter4', 'chapter7', 'quiz']
```

---

## 6. Explanation of Key Mechanics

1. **`Counter` Missing Key Behavior:** Unlike a plain `dict`, accessing `freq["missing"]` on a `Counter` does **not** raise `KeyError`; it returns `0` cleanly.
2. **`defaultdict` Factory Callable:** The first argument passed to `defaultdict(...)` must be a **callable** (like `list`, `int`, `set`, or `lambda: "N/A"`), NOT a literal value like `defaultdict([])`.
3. **`deque` Thread-Safe Ends:** Implemented as a doubly-linked list of blocks in C, making `append`, `appendleft`, `pop`, and `popleft` $O(1)$ operations.

---

## 7. Important Points & Best Practices

1. **Use `Counter(iterable)` instead of manual counting loops** — it's implemented in C and concise.
2. **Always pass `list` (not `[]`) to `defaultdict(list)`** because it needs a zero-argument factory function.
3. **Remember `defaultdict` inserts a default key even on read!** Checking `if d["missing"]` creates `"missing": []` in the dict. Use `"missing" in d` or `d.get("missing")` to avoid accidental insertion.
4. **Use `deque` for FIFO queues and BFS in DSA** instead of `list.pop(0)`.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `defaultdict(0)` | `TypeError: first argument must be callable` | Pass `int`: `defaultdict(int)` |
| Mutating `namedtuple` via `book.price = 10` | Raises `AttributeError` (tuples are immutable) | Use `book._replace(price=10)` |
| Using `list.pop(0)` for large queues | $O(n)$ performance bottleneck | Use `deque.popleft()` ($O(1)$) |
| Accidental key creation in `defaultdict` | `d['unknown']` creates empty entry | Check `if 'unknown' in d:` first |

---

## 9. Quick Revision Cheat Sheet

```python
from collections import Counter, defaultdict, namedtuple, deque, ChainMap

c = Counter("banana")                  # {'a': 3, 'n': 2, 'b': 1}
d = defaultdict(set)                   # Auto-creates empty set on miss
Point = namedtuple("Point", "x y")     # p = Point(3, 4); p.x -> 3
q = deque([1, 2], maxlen=5)            # O(1) appendleft / popleft
cfg = ChainMap(override, defaults)     # Layered dict lookup
```

---

## 10. Practice Questions & Answers

### Q1: Why is `collections.deque` faster than a Python `list` for queue (`pop(0)`) operations?
**Answer:** `list.pop(0)` shifts every remaining element left in memory ($O(n)$). `deque.popleft()` updates a pointer in $O(1)$ constant time.

### Q2: How do you find the top 3 most frequent characters in `"mississippi"` using `Counter`?
**Answer:** `Counter("mississippi").most_common(3)` -> `[('i', 4), ('s', 4), ('p', 2)]`.

### Q3: What happens if you write `d = defaultdict([])`?
**Answer:** It raises `TypeError: first argument must be callable or None` because `[]` is a list instance, not the callable `list` constructor.

### Q4: How can you "modify" a field on a `namedtuple` instance?
**Answer:** `namedtuple` is immutable, so you create an updated copy with `record._replace(field=new_value)`.

### Q5: Write a 5-line function using `defaultdict(list)` to group words by their first letter.
```python
from collections import defaultdict

def group_by_first_letter(words):
    grouped = defaultdict(list)
    for w in words:
        grouped[w[0].lower()].append(w)
    return dict(grouped)
```
