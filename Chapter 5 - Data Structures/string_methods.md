# Python Strings & Essential String Methods

Strings (`str`) are ordered, **immutable** sequences of Unicode characters. Almost every real-world script—from reading user inputs and cleaning CSV data to formatting terminal reports—depends heavily on Python's rich string API.

---

## 1. Definition

- **`str` (String):** An immutable sequence data type storing text (`"Hello"`, `'Python'`, `"""Multi-line"""`).
- **Immutability:** Once a string is created in memory, individual characters cannot be altered in place (`s[0] = "A"` raises `TypeError`); every string method returns a **brand-new string**.

---

## 2. Why Mastering String Methods Matters

- **Data Cleaning:** Real-world files and user forms arrive with stray whitespace (`"  alok\n"`), mixed casing, and inconsistent delimiters.
- **Zero-Loop Performance:** Python's `str.join()`, `str.split()`, and `str.replace()` run in optimized C under the hood.
- **Clean Output Formatting:** f-strings (`f"{val:>10,.2f}"`) produce readable tables, invoices, and logs cleanly.

---

## 3. Essential String Methods Reference

| Method | Purpose | Example |
|---|---|---|
| `.strip()` / `.lstrip()` / `.rstrip()` | Remove leading/trailing whitespace | `"  hi  ".strip()` -> `"hi"` |
| `.lower()` / `.upper()` / `.title()` | Case conversion | `"pyTHon".lower()` -> `"python"` |
| `.split(sep)` | Break string into a `list` | `"a,b,c".split(",")` -> `['a', 'b', 'c']` |
| `sep.join(iterable)` | Join strings efficiently | `"-".join(["2026", "12"])` -> `"2026-12"` |
| `.replace(old, new)` | Return copy with replacements | `"hi java".replace("java", "py")` |
| `.find(sub)` / `.index(sub)` | Search substring index | `find` returns `-1`; `index` raises `ValueError` |
| `.startswith(p)` / `.endswith(s)` | Prefix/suffix boolean check | `"app.py".endswith(".py")` -> `True` |
| `.removeprefix()` / `.removesuffix()` | Strip exact prefix/suffix (3.9+) | `"pre_name".removeprefix("pre_")` -> `"name"` |
| `.isdigit()` / `.isalpha()` / `.isalnum()` | Validate character composition | `"123".isdigit()` -> `True` |

---

## 4. Practical Examples

### Example 1: Efficient String Building (`join` vs `+` in Loops)
```python
words = ["Python", "is", "clean", "and", "fast"]
sentence = " ".join(words)  # O(n) single allocation
print(sentence)             # Python is clean and fast
```

### Example 2: f-String Alignment & Formatting
```python
name, score = "Alok", 94.567
print(f"{name:<10} | {score:>6.2f}%")  # Alok       |  94.57%
```

---

## 5. Expected Output (`string_methods.py`)

```text
======================================================================
  1. STRING INDEXING, SLICING & REVERSAL
======================================================================
Original      : 'Python Programming'
First char    : 'P' | Last char: 'g'
Slice [0:6]   : 'Python'
Slice [7:]    : 'Programming'
Every 2nd char: 'Pto rgamn'
Reversed [::-1]: 'gnimmargorP nohtyP'
...
======================================================================
  7. PRACTICAL STRING ALGORITHMS
======================================================================
  'Racecar' -> Palindrome? True
  'A man a plan a canal Panama' -> Palindrome? True
  'Python' -> Palindrome? False
```

---

## 6. Explanation of Key Mechanics

1. **Slicing `s[start:stop:step]`:** Includes `start`, excludes `stop`. Using negative step `[::-1]` reverses the string cleanly without modifying the original.
2. **`split()` vs `split(" ")` Trap:**
   - `"a   b".split()` (no arguments) splits on **any run of whitespace** and ignores leading/trailing spaces -> `['a', 'b']`.
   - `"a   b".split(" ")` splits strictly on each single space -> `['a', '', '', 'b']`.
3. **Why `.strip()` Is Not `.replace()`:** `s.strip("ab")` removes *any* combination of `'a'` and `'b'` from **both ends**, NOT the middle! For exact prefixes/suffixes (like stripping `".csv"`), always prefer `.removesuffix(".csv")` (Python 3.9+).

---

## 7. Important Points & Best Practices

1. **Always capture the return value:** Writing `name.strip()` alone discards the result; assign `name = name.strip()`.
2. **Use `" ".join(parts)` instead of `+=` inside loops:** Repeated string concatenation copies strings repeatedly ($O(n^2)$); `join()` allocates once ($O(n)$).
3. **Prefer `f"..."` (f-strings)** over old `%` or `.format()` formatting for readability and speed.
4. **Use `.find()` when a missing substring is normal** (`-1` check), or `in` (`if "error" in line:`) for simple membership.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `s.upper()` without assignment | Original `s` stays unchanged | `s = s.upper()` |
| `s[0] = 'X'` | `TypeError` (`str` is immutable) | Build new string: `'X' + s[1:]` |
| `"log.txt".strip(".txt")` | Strips characters (`t`, `x`, `.`) greedily from ends! | Use `"log.txt".removesuffix(".txt")` |
| `", ".join([1, 2, 3])` | `TypeError` (expects `str` items, not `int`) | `", ".join(map(str, [1, 2, 3]))` |

---

## 9. Quick Revision Notes

```python
s = "  Hello Python  "
s.strip().lower()                 # "hello python"
s[::-1]                           # Reverse string
" | ".join(["A", "B", "C"])       # "A | B | C"
f"{499.5:>8,.2f}"                 # "  499.50"
"file.py".removesuffix(".py")     # "file"
```

---

## 10. Practice Questions & Answers

### Q1: What is the difference between `s.find("x")` and `s.index("x")` when `"x"` is absent?
**Answer:** `s.find("x")` returns `-1`, while `s.index("x")` raises `ValueError`.

### Q2: Why does `"banana.csv".rstrip(".csv")` produce `"banana"` safely, while `"specs.csv".rstrip(".csv")` might behave unexpectedly?
**Answer:** `.rstrip(".csv")` strips any character in the set `{'.', 'c', 's', 'v'}` from the right! So `"specs.csv".rstrip(".csv")` returns `"spe"`! Use `.removesuffix(".csv")` instead.

### Q3: How do you split `"  one   two   three  "` into `['one', 'two', 'three']`?
**Answer:** Call `"  one   two   three  ".split()` with **no arguments**.

### Q4: Why is `"".join(items)` preferred over `res += item` inside a long loop?
**Answer:** Strings are immutable, so repeated `+=` creates many intermediate copies. `"".join()` measures total length first and builds the string in a single pass.

### Q5: Write a 1-line function to check if two words are anagrams (ignoring case and spaces).
```python
def are_anagrams(a: str, b: str) -> bool:
    return sorted(a.replace(" ", "").lower()) == sorted(b.replace(" ", "").lower())
```
