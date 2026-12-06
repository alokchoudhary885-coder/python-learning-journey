# Python Dunder (Magic) Methods & Operator Overloading

Python's **Dunder** (short for **D**ouble **UNDER**score) methods — also known as **Magic Methods** or **Special Methods** — are special hook methods surrounded by `__...__` (such as `__init__`, `__str__`, `__add__`, `__len__`). They allow your custom classes to integrate seamlessly with Python's built-in functions, operators, loops, and collections.

---

## 1. Definition

- **Dunder Method:** A method with double leading and trailing underscores (`__method__`) invoked automatically by Python's interpreter when using operators (`+`, `==`, `<`), built-in functions (`len()`, `str()`, `repr()`), indexing (`obj[0]`), or calling (`obj()`).
- **Operator Overloading:** Giving standard Python operators (`+`, `-`, `*`, `==`) custom meaning for user-defined classes via dunder methods.

---

## 2. Why Use Dunder Methods?

- **Pythonic APIs:** Writing `v1 + v2` and `len(playlist)` feels natural compared to verbose Java-style `v1.add(v2)` or `playlist.getLength()`.
- **Better Debugging:** Defining `__repr__` turns cryptic `<Vector2D object at 0x000001A2...>` prints into readable `Vector2D(x=3, y=4)`.
- **Cleaner Domain Modeling:** Lets mathematical objects (`Vector`, `Matrix`, `Money`), playlists, or stateful calculators obey standard Python protocols.

---

## 3. Essential Dunder Methods Reference

| Dunder Method | Triggered By | Purpose |
|---|---|---|
| `__init__(self, ...)` | `MyClass(...)` | Initialize new instance attributes |
| `__str__(self)` | `print(obj)`, `str(obj)`, `f"{obj}"` | Friendly, readable string for end users |
| `__repr__(self)` | `repr(obj)`, interactive console, lists | Unambiguous developer/debug string |
| `__add__(self, other)` | `a + b` | Custom addition |
| `__sub__(self, other)` | `a - b` | Custom subtraction |
| `__mul__(self, other)` | `a * b` | Custom multiplication |
| `__eq__(self, other)` | `a == b` | Value equality comparison |
| `__lt__(self, other)` | `a < b`, `sorted(...)` | Less-than ordering |
| `__len__(self)` | `len(obj)` | Return item count (must be `int >= 0`) |
| `__getitem__(self, key)` | `obj[key]`, slicing, `for x in obj:` | Index & slice access |
| `__contains__(self, item)` | `item in obj` | Membership testing |
| `__call__(self, *args)` | `obj(...)` | Make an object callable like a function |

---

## 4. Practical Examples

### Example 1: `__repr__` vs `__str__` & `+` Overloading
```python
class Vector2D:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):
        return f"Vector2D(x={self.x}, y={self.y})"

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        if not isinstance(other, Vector2D):
            return NotImplemented
        return Vector2D(self.x + other.x, self.y + other.y)

print(Vector2D(3, 4) + Vector2D(1, 2))  # (4, 6)
```

### Example 2: `@dataclass` Auto-Generated Dunder Methods
```python
from dataclasses import dataclass

@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: float
# Automatically creates __init__, __repr__, and __eq__!
```

---

## 5. Expected Output (`dunder_magic_methods.py`)

```text
======================================================================
  1. __REPR__, __STR__, AND ARITHMETIC OPERATORS (+, -, *, ==, <)
======================================================================
str(v1)       : (3, 4)
repr(v1)      : Vector2D(x=3, y=4)
v1 + v2       : (4, 6)
v1 - v2       : (2, 2)
v1 * 3        : (9, 12)
v1 == v2      : False
v2 < v1 (mag) : True (|(1, 2)|=2.24 < |(3, 4)|=5.00)
...
```

---

## 6. Explanation of Key Mechanics

1. **`__str__` vs `__repr__`:**
   - If you only implement **one**, implement `__repr__`! Python falls back to `__repr__` when `str(obj)` is called, whereas `repr(obj)` (and printing a list of objects `[v1, v2]`) does **not** fall back to `__str__`.
2. **Return `NotImplemented` (Not Raise `TypeError`) in Operators:**
   - Returning `NotImplemented` from `__add__` lets Python try the right-hand operand's reflected method (`other.__radd__(self)`) before raising `TypeError`.
3. **Why `__getitem__` Also Enables `for` Loops:**
   - Even without `__iter__`, Python can iterate over any object defining `__getitem__` starting at index `0` until `IndexError`.

---

## 7. Important Points & Best Practices

1. **Always implement `__repr__` on custom classes** for effortless debugging.
2. **Keep `__len__` returning non-negative integers** (`>= 0`), otherwise `len(obj)` raises `ValueError`.
3. **Avoid mutating `self` inside `__add__`:** `a + b` should return a **new** object without altering `a` or `b`.
4. **Use `@dataclass` for simple data containers** instead of writing repetitive `__init__`/`__repr__`/`__eq__` boilerplate by hand.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| Mutating `self.x += other.x` inside `__add__` | `c = a + b` secretly mutates `a`! | Return a fresh `Vector2D(self.x + other.x, ...)` |
| Returning `None` from `__str__` | `TypeError: __str__ returned non-string` | Always return a `str` |
| Inventing custom `__my_dunder__` names | Reserved for Python internals | Use normal names or single underscore `_helper` |
| Defining `__eq__` without knowing hash impact | Unhashable instances (`__hash__` becomes `None`) | Implement `__hash__` or use `@dataclass(frozen=True)` |

---

## 9. Quick Revision Notes

- `print(x)` -> calls `__str__`, falls back to `__repr__`.
- `x + y` -> calls `x.__add__(y)`.
- `len(x)` -> calls `x.__len__()`.
- `x[i]` -> calls `x.__getitem__(i)`.
- `k in x` -> calls `x.__contains__(k)`.
- `x(arg)` -> calls `x.__call__(arg)`.

---

## 10. Practice Questions & Answers

### Q1: What is the difference between `__str__` and `__repr__`?
**Answer:** `__str__` produces a readable string for end users (`print`), while `__repr__` produces an unambiguous debug string for developers (and serves as the fallback when `__str__` isn't defined).

### Q2: Why should `__add__` return `NotImplemented` instead of `False` or raising `TypeError` for unknown types?
**Answer:** Returning `NotImplemented` signals Python to check if the right operand defines `__radd__` before failing with a clear `TypeError`.

### Q3: Which dunder method makes an object callable like `obj(10)`?
**Answer:** `__call__(self, ...)`. You can test whether an object supports it using `callable(obj)`.

### Q4: How can you avoid writing manual `__init__`, `__repr__`, and `__eq__` for simple model classes?
**Answer:** Decorate the class with `@dataclass` from the built-in `dataclasses` module.

### Q5: Write a `Money` class supporting `print()` and `+` addition.
```python
class Money:
    def __init__(self, amount: float):
        self.amount = amount

    def __str__(self):
        return f"Rs. {self.amount:.2f}"

    def __add__(self, other):
        return Money(self.amount + other.amount)
```
