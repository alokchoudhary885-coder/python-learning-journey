# Python Comprehensions: Complete Guide & Reference

Python **comprehensions** are one of the most distinctive and cherished features of the language. They provide an elegant, readable, and often more performant syntax for constructing lists, dictionaries, sets, and generators in a single expression.

---

## 1. Definition & Core Concept

A **comprehension** is a syntactic shorthand for creating a new collection by applying a transformation and/or a filter to an existing iterable, all within a compact, inline expression.

### Four Types of Comprehensions:
| Comprehension Type | Syntax | Output |
|---|---|---|
| **List** | `[expr for x in iterable if condition]` | A new `list` |
| **Dictionary** | `{key_expr: val_expr for x in iterable if condition}` | A new `dict` |
| **Set** | `{expr for x in iterable if condition}` | A new `set` |
| **Generator** | `(expr for x in iterable if condition)` | A lazy `generator` object |

---

## 2. Why Do We Use Comprehensions?

### Traditional Approach (Verbose):
```python
squares = []
for n in range(1, 11):
    squares.append(n ** 2)
```

### Comprehension Approach (Pythonic):
```python
squares = [n ** 2 for n in range(1, 11)]
```

### Key Advantages:
1. **Readability:** Expresses the intent in a single mathematical-notation-like line.
2. **Less Code:** Removes boilerplate (`initialize → loop → append → result`).
3. **Performance:** CPython optimizes list comprehensions with dedicated `LIST_APPEND` bytecode, making them measurably faster than equivalent `for + append` loops (typically 10–40% faster).
4. **Functional Style:** Encourages immutability and declarative rather than imperative programming.

---

## 3. Syntax Deep Dive

### Full Grammar:
```python
# List Comprehension
result = [expression for variable in iterable if condition]

# Dictionary Comprehension
result = {key_expr: value_expr for variable in iterable if condition}

# Set Comprehension
result = {expression for variable in iterable if condition}

# Generator Expression
result = (expression for variable in iterable if condition)

# Nested Comprehension (Flattening)
flat = [inner_val for outer in nested_list for inner_val in outer]

# Conditional (Ternary) in Expression
result = [val_if_true if condition else val_if_false for x in iterable]
```

---

## 4. Step-by-Step Examples

### Example 1: Transform + Filter
```python
# Get squares of only even numbers from 1–20
even_squares = [n ** 2 for n in range(1, 21) if n % 2 == 0]
print(even_squares)
# [4, 16, 36, 64, 100, 144, 196, 256, 324, 400]
```

### Example 2: Dictionary Comprehension
```python
fruits = ["apple", "mango", "banana"]
fruit_lengths = {fruit: len(fruit) for fruit in fruits}
print(fruit_lengths)
# {'apple': 5, 'mango': 5, 'banana': 6}
```

### Example 3: Set Comprehension (Unique Values)
```python
sentence = "the quick brown fox quick jumps"
unique_words = {word for word in sentence.split()}
print(unique_words)
# {'the', 'fox', 'quick', 'jumps', 'brown'}  (no duplicate 'quick')
```

### Example 4: Generator Expression with Aggregation
```python
import sys
n = 1_000_000

# Lazy computation — same value as list, but constant memory usage
gen_sum = sum(x ** 2 for x in range(n))

# Avoid unnecessary wrapping in a list when aggregating
# ✅ sum(x**2 for x in ...)  — generator, no list allocated
# ❌ sum([x**2 for x in ...]) — list comprehension first, then sum
```

### Example 5: Nested Comprehension (Matrix Flatten)
```python
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat_matrix = [num for row in matrix for num in row]
print(flat_matrix)
# [1, 2, 3, 4, 5, 6, 7, 8, 9]
```

---

## 5. Expected Output

When running `comprehensions.py`:
```text
======================================================================
  1. BASIC LIST COMPREHENSION: TRANSFORMATION
======================================================================
Traditional approach : [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
Comprehension approach: [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
Results match: True

Celsius to Fahrenheit conversion:
    0°C = 32.0°F
   10°C = 50.0°F
   20°C = 68.0°F
   30°C = 86.0°F
   40°C = 104.0°F
  100°C = 212.0°F

======================================================================
  2. LIST COMPREHENSION WITH FILTER CONDITIONS
======================================================================
All numbers  : [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
Even numbers : [2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
Prime numbers: [2, 3, 5, 7, 11, 13, 17, 19]

All names : ['Alok', 'Ravi', 'Siddharth', 'John', 'Priya', 'Abhishek', 'Sam']
Long names: ['Siddharth', 'Abhishek']
...
```

---

## 6. Detailed Explanation: Performance & Internal Mechanics

1. **Bytecode Optimization:** Python's `dis` module reveals that list comprehensions use `LIST_APPEND` bytecode, which is a C-level operation and faster than the `CALL_METHOD` path invoked by `list.append()` in a regular loop.
2. **Generator vs. List:** A list comprehension `[x for x in range(n)]` immediately builds a list in RAM. A generator expression `(x for x in range(n))` produces a lazy iterator object occupying constant memory (~104–208 bytes depending on Python version) regardless of `n`.
3. **Scope Leakage:** In Python 2, the loop variable of a list comprehension leaked into the surrounding scope. In Python 3, comprehensions have their own scope (similar to functions), preventing accidental name pollution.
4. **Multiple `for` clauses:** These are evaluated left-to-right: the left `for` is the outer loop, the right `for` is the inner loop. This mirrors the natural reading order of nested `for` loops.

---

## 7. Important Points & Best Practices

1. **Use comprehensions for simple, readable transformations.** For complex multi-step logic, use a regular `for` loop.
2. **Never use a comprehension purely for side effects** (e.g., `[print(x) for x in items]`). This creates an unnecessary throwaway list; use a plain `for` loop instead.
3. **Use generator expressions when aggregating** (`sum()`, `max()`, `any()`, `all()`). No list intermediate means zero extra allocation.
4. **Keep comprehensions on one line** (or at most 2–3 lines with well-formatted line breaks) for readability. Very long comprehensions belong in helper functions.
5. **Avoid deeply nested comprehensions.** Two levels is usually fine; three or more levels should be replaced with named generator functions.

---

## 8. Common Pitfalls & Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Using `[print(x) for x in items]` | Creates wasteful throw-away list | Use `for x in items: print(x)` |
| `sum([x**2 for x in range(n)])` | Creates full list then sums it | `sum(x**2 for x in range(n))` (generator) |
| Overly complex comprehension | Unreadable, bug-prone | Extract to named function + regular loop |
| Expecting dict comp to preserve order | Pre-Python 3.7 dicts were unordered | Python 3.7+ dicts maintain insertion order |
| Filtering with side effects in condition | `if log_and_check(x)` causes hidden I/O | Separate pure condition from effects |

---

## 9. Quick Revision Cheat Sheet

```python
# ✅ List comprehension with filter
evens = [x for x in range(20) if x % 2 == 0]

# ✅ Dict comprehension
length_map = {word: len(word) for word in ["hello", "world"]}

# ✅ Set comprehension (unique values)
unique_chars = {c.lower() for c in "Hello World" if c.isalpha()}

# ✅ Generator expression (lazy, low memory)
total = sum(x ** 2 for x in range(1000))

# ✅ Nested comprehension (flatten 2D list)
flat = [item for sublist in matrix for item in sublist]

# ✅ Ternary inside comprehension
labels = ["even" if x % 2 == 0 else "odd" for x in range(10)]
```

---

## 10. Practice Questions & Assignments with Solutions

### Q1: Write a list comprehension that returns the cube of all odd numbers from 1 to 20.
```python
odd_cubes = [n ** 3 for n in range(1, 21) if n % 2 != 0]
print(odd_cubes)
# [1, 27, 125, 343, 729, 1331, 2197, 3375, 4913, 6859]
```

### Q2: Create a dictionary comprehension that maps each character of a string to its ASCII code.
```python
text = "Python"
ascii_map = {char: ord(char) for char in text}
print(ascii_map)
# {'P': 80, 'y': 121, 't': 116, 'h': 104, 'o': 111, 'n': 110}
```

### Q3: Use a set comprehension to extract all unique vowels from a paragraph.
```python
text = "The quick brown fox jumps over the lazy dog"
vowels = {c.lower() for c in text if c.lower() in "aeiou"}
print(sorted(vowels))
# ['a', 'e', 'i', 'o', 'u']
```

### Q4: Write a generator expression to compute the sum of all numbers from 1 to 10,000 that are divisible by both 3 and 5.
```python
divisible_by_15 = sum(n for n in range(1, 10001) if n % 15 == 0)
print(divisible_by_15)  # 3331665
```

### Q5: When should you NOT use a list comprehension?
**Answer:** Avoid list comprehensions in these cases:
1. **Side effects only:** If you just want to call `print()` or modify external state, use a regular `for` loop — a list comprehension would wastefully build a list of `None`.
2. **Complex conditional logic:** If the transformation requires multi-line `if-elif-else` chains, the comprehension becomes unreadable.
3. **Multiple sequential operations:** If the pipeline has three or more stages, using generator functions and chaining them is cleaner.
4. **Performance-critical inner loops:** Profile first; for tight hot-loop code, `numpy` vectorized operations are significantly faster than any comprehension.
