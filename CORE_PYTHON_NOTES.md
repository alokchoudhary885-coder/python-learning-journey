# Core Python Complete Notes (Chapter 0 to Exception Handling)

> **Author:** Alok Choudhary  
> **Scope:** Complete revision handbook covering **Chapter 0 (Getting Started)** through **Chapter 7 (File Handling & Exception Handling)** — designed for fast revision, interviews, and practical coding clarity.

---

## Table of Contents

1. [Chapter 0 — Getting Started](#chapter-0--getting-started)
2. [Chapter 1 — Python Fundamentals](#chapter-1--python-fundamentals)
3. [Chapter 2 — Data Types & Operators](#chapter-2--data-types--operators)
4. [Chapter 3 — Control Flow & Loops](#chapter-3--control-flow--loops)
5. [Chapter 4 — Functions, Modules, Decorators & Generators](#chapter-4--functions-modules-decorators--generators)
6. [Chapter 5 — Data Structures & Comprehensions](#chapter-5--data-structures--comprehensions)
7. [Chapter 6 — Object-Oriented Programming (OOP)](#chapter-6--object-oriented-programming-oop)
8. [Chapter 7 — File Handling & Exception Handling](#chapter-7--file-handling--exception-handling)
9. [Top 10 Quick Revision Interview Q&As](#top-10-quick-revision-interview-qas)

---

## Chapter 0 — Getting Started

- **Reference:** [Chapter 0 - Getting Started/notes.md](Chapter%200%20-%20Getting%20Started/notes.md) | [01_hello_world.py](Chapter%200%20-%20Getting%20Started/01_hello_world.py)

### Key Concepts
- `print()` sends output to the terminal and automatically appends a newline (`\n`) by default.
- Python is **case-sensitive**: `print("Hi")` works; `Print("Hi")` raises `NameError`.
- Strings can use single quotes `'...'` or double quotes `"..."`.
- Run any script from terminal using `python script_name.py` (or `python "Folder With Spaces/script.py"`).

```python
print("Hello, World!")
print("Name:", "Alok", sep=" -> ", end="!\n")
```

---

## Chapter 1 — Python Fundamentals

- **Reference:** [Chapter 1 - Python Fundamentals/notes.md](Chapter%201%20-%20Python%20Fundamentals/notes.md) | [expressions_and_statements.py](Chapter%201%20-%20Python%20Fundamentals/expressions_and_statements.py)

### Key Concepts
- **Dynamic Typing:** Variables do not require type declarations (`x = 10` then `x = "Alok"`).
- **Naming Rules:** Start with a letter or `_`; never start with a digit or use reserved keywords (`if`, `def`, `class`).
- **Comments:** `#` for single-line comments; `"""..."""` for multi-line docstrings.
- **Indentation:** Python uses **4 spaces** instead of curly braces `{}` to define blocks. Mixing tabs and spaces triggers `IndentationError` / `TabError`.
- **Expression vs Statement:**
  - *Expression:* Evaluates to a value (`5 + 3`, `x > 10`).
  - *Statement:* Performs an action (`x = 8`, `if x > 5:`, `return x`).

---

## Chapter 2 — Data Types & Operators

- **Reference:** [Chapter 2 - Data Types & Operators/notes.md](Chapter%202%20-%20Data%20Types%20%26%20Operators/notes.md) | [practice.py](Chapter%202%20-%20Data%20Types%20%26%20Operators/practice.py)

### Core Scalar Data Types
| Type | Example | Notes |
|---|---|---|
| `int` | `21`, `-5` | Arbitrary-precision integers |
| `float` | `99.5`, `2.0` | Floating-point decimals |
| `str` | `"Alok"` | Immutable sequence of characters |
| `bool` | `True`, `False` | Subclass of `int` (`True == 1`, `False == 0`) |

### Operators Cheat Sheet
- **Arithmetic:** `+`, `-`, `*`, `/` (always returns `float`), `//` (floor division), `%` (remainder), `**` (power).
- **Comparison:** `==`, `!=`, `>`, `<`, `>=`, `<=`.
- **Logical:** `and`, `or`, `not` (uses short-circuit evaluation).
- **Type Casting:** `int("45")`, `float("3.14")`, `str(100)`, `bool(0)`.
  - `"Age: " + 21` raises `TypeError` — use `f"Age: {21}"` or `"Age: " + str(21)`.

---

## Chapter 3 — Control Flow & Loops

- **Reference:** [conditional_statements.md](Chapter%203%20-%20Control%20Flow/conditional_statements.md) | [loops_and_iteration.md](Chapter%203%20-%20Control%20Flow/loops_and_iteration.md)

### Decision Making
```python
if score >= 90:
    grade = "A+"
elif score >= 60:
    grade = "Pass"
else:
    grade = "Fail"
```
- Python 3.10+ also supports **Structural Pattern Matching** (`match` / `case`).

### Loops & Control Keywords
| Construct | Purpose |
|---|---|
| `for x in seq:` | Iterate over sequences/iterables (`range()`, `list`, `str`, `dict`) |
| `while cond:` | Repeat as long as condition remains `True` |
| `break` | Exit the nearest loop immediately |
| `continue` | Skip remaining body of current iteration and jump to next |
| `pass` | No-op placeholder where syntax requires a body |
| `for...else` / `while...else` | `else` runs **only if** the loop finished normally without hitting `break` |

---

## Chapter 4 — Functions, Modules, Decorators & Generators

- **Reference:** [Chapter 4 README](Chapter%204%20-%20Functions/README.md) | [decorators.md](Chapter%204%20-%20Functions/decorators.md) | [generators_and_iterators.md](Chapter%204%20-%20Functions/generators_and_iterators.md)

### 1. Arguments & Scope
- **Argument Types (Order Matters):** Positional -> `*args` (tuple of extra positional args) -> Keyword / Default -> `**kwargs` (dict of extra keyword args).
- **Scope (LEGB Rule):** Local -> Enclosing -> Global -> Built-in. Use `global var` carefully when mutating module-level state inside a function.

### 2. Functional Programming Tools
- **`lambda args: expr`:** Single-expression anonymous function (best for short inline callbacks, not complex logic).
- **`map(fn, iter)`:** Transforms every item lazily.
- **`filter(fn, iter)`:** Keeps items where `fn(item)` is truthy.
- **`functools.reduce(fn, iter)`:** Reduces iterable cumulatively to one value.
- **Recursion:** Function calling itself with a strict **base case** to stop infinite stack growth.

### 3. Modules & Special Variables
- **Import Hierarchy:** `sys.modules` cache -> `sys.meta_path` finders -> `sys.path` directories. Never name your file `random.py` or `math.py` (module shadowing!).
- **Special Variables:** `__name__` equals `"__main__"` when executed directly, or module name when imported. Guard runnable entry points with `if __name__ == "__main__":`.

### 4. Decorators & Generators
- **Decorator (`@decorator`):** Wrapper around a function (`func = decorator(func)`). Always use `@functools.wraps(func)` to keep `__name__` and `__doc__`, accept `(*args, **kwargs)`, and `return result`.
- **Iterators & Generators:** Iterables implement `__iter__()`; Iterators implement `__iter__()` + `__next__()` (raising `StopIteration` when done). Functions using `yield` return lazy **generators** that suspend local state and save huge amounts of RAM.

---

## Chapter 5 — Data Structures & Comprehensions

- **Reference:** [lists_in_python.md](Chapter%205%20-%20Data%20Structures/lists_in_python.md) | [tuples_in_python.md](Chapter%205%20-%20Data%20Structures/tuples_in_python.md) | [sets_in_python.md](Chapter%205%20-%20Data%20Structures/sets_in_python.md) | [dictionaries_in_python.md](Chapter%205%20-%20Data%20Structures/dictionaries_in_python.md) | [comprehensions.md](Chapter%205%20-%20Data%20Structures/comprehensions.md)

### Built-in Collections Comparison
| Structure | Literal | Ordered? | Mutable? | Duplicates? | Best For |
|---|---|---|---|---|---|
| **`list`** | `[1, 2, 3]` | Yes | Yes | Allowed | Ordered dynamic sequences |
| **`tuple`** | `(1, 2,)` | Yes | **No** | Allowed | Fixed records, dict keys, safe unpacking |
| **`set`** | `{1, 2}` (`set()` for empty) | No | Yes (`frozenset` no) | **No** | $O(1)$ membership test, deduplication, union/intersection |
| **`dict`** | `{"a": 1}` | Insertion order (3.7+) | Yes | Keys unique | $O(1)$ key-value lookup, JSON-like records |

### Comprehensions Syntax
```python
squares   = [x ** 2 for x in range(10) if x % 2 == 0]       # List
word_len  = {w: len(w) for w in ["python", "oop"]}          # Dict
vowels    = {c for c in "education" if c in "aeiou"}        # Set
total     = sum(x ** 2 for x in range(1000))                # Generator (no list in RAM)
```

---

## Chapter 6 — Object-Oriented Programming (OOP)

- **Reference:** [Chapter 6 README](Chapter%206%20-%20Object-Oriented%20Programming%20(OOP)/README.md) | [oop_principles.md](Chapter%206%20-%20Object-Oriented%20Programming%20(OOP)/oop_principles.md) | [static_and_local_variables.md](Chapter%206%20-%20Object-Oriented%20Programming%20(OOP)/static_and_local_variables.md)

### 1. Variables & Methods in OOP
| Variable Type | Where Declared | Memory Copy | Accessed Via |
|---|---|---|---|
| **Instance Variable** | Inside `__init__` / instance methods via `self.x`, or via `obj.x` | Separate copy per object (`obj.__dict__`) | `self.x` inside class, `obj.x` outside |
| **Static / Class Variable** | Directly inside class body (`ClassName.x = ...`) | **Single shared copy** across all objects | `ClassName.x` (best) or `cls.x` |
| **Local Variable** | Inside a method without `self` or `cls` | Temporary stack frame only during call | Only inside that method |

- **Instance Method (`def m(self)`):** Works on object state (`self`).
- **Class Method (`@classmethod def m(cls)`):** Works on class/static data (`cls`); great for alternative constructors.
- **Static Method (`@staticmethod def m()`):** Utility helper inside class namespace without `self` or `cls`.

### 2. The 4 Pillars of OOP
1. **Encapsulation:** Bundling data + methods together and restricting access (`_protected`, `__private` name mangling, `@property` getters/setters).
2. **Abstraction:** Hiding internal implementation and enforcing contracts via `abc.ABC` and `@abstractmethod`.
3. **Inheritance:** Reusing and extending behavior (`class Child(Parent):`, `super().__init__(...)`). Supports Single, Multilevel, Multiple (resolved via C3 **MRO** — `ClassName.mro()`), Hierarchical, and Hybrid.
4. **Polymorphism:** Same interface behaving differently depending on object type (Method Overriding, Duck Typing, Operator Overloading).

---

## Chapter 7 — File Handling & Exception Handling

- **Reference:** [file_handling.md](Chapter%207%20-%20File%20Handling%20%26%20Exception%20Handling/file_handling.md) | [json_handling.md](Chapter%207%20-%20File%20Handling%20%26%20Exception%20Handling/json_handling.md) | [csv_handling.md](Chapter%207%20-%20File%20Handling%20%26%20Exception%20Handling/csv_handling.md) | [exception_handling.md](Chapter%207%20-%20File%20Handling%20%26%20Exception%20Handling/exception_handling.md) | [advanced_exception_handling.md](Chapter%207%20-%20File%20Handling%20%26%20Exception%20Handling/advanced_exception_handling.md)

### 1. File Handling Essentials
- **Modes:** `'r'` (read, errors if missing), `'w'` (write/overwrite), `'a'` (append), `'x'` (create exclusively), `'b'` (binary).
- **Always use `with` + `encoding="utf-8"`:** Automatically closes the file even if an error happens inside the block.
- **Pointer Navigation:** `f.tell()` returns current byte position; `f.seek(0)` rewinds to start.
- **Structured Files:**
  - `json.dump()` / `json.load()` (files) & `json.dumps()` / `json.loads()` (strings).
  - `csv.reader` / `csv.DictReader` & `csv.writer` / `csv.DictWriter` — always pass `newline=""` when opening CSV files for writing on Windows.

### 2. Exception Handling Complete Flow
```python
try:
    data = int(raw_value)
    result = 100 / data
except ValueError as err:
    print(f"Invalid integer: {err}")
except ZeroDivisionError:
    print("Cannot divide by zero!")
else:
    # Runs ONLY when 'try' succeeds with ZERO exceptions
    print(f"Result: {result}")
finally:
    # ALWAYS runs (even if an exception occurs or 'return' executes)
    print("Cleanup complete.")
```

### 3. Hierarchy & Best Practices
- **Hierarchy:** `BaseException` -> `SystemExit`, `KeyboardInterrupt`, and **`Exception`** (all normal runtime errors inherit from `Exception`).
- **Never use bare `except:`** — it catches `Ctrl+C` (`KeyboardInterrupt`). Use `except SpecificError:` or at most `except Exception as err:`.
- **Specific Before General:** Always place `except ValueError:` *above* `except Exception:`.
- **Custom Exceptions:** Subclass `Exception`:
  ```python
  class InsufficientFundsError(Exception):
      pass
  ```
- **Exception Chaining:** Use `raise DomainError("msg") from original_err` to keep root-cause `__cause__`, or `from None` to hide noisy internal traces.
- **Assertions (`assert`):** For internal developer sanity checks only — **never** for user/input validation (disabled under `python -O`).
- **Custom Context Managers:** Implement `__enter__` + `__exit__` (or `@contextlib.contextmanager`) for clean `with` resource safety.

---

## Top 10 Quick Revision Interview Q&As

1. **Why is `{}` an empty dictionary and not an empty set?**  
   Because dictionary syntax existed first; use `set()` to create an empty set.
2. **What is the difference between `is` and `==`?**  
   `==` compares values; `is` compares object identity (`id()` in memory).
3. **Why should mutable objects (like `[]`) NOT be used as default function arguments?**  
   Default arguments are evaluated once at function definition time, so all calls share the same list unless `None` is used as a sentinel.
4. **What does `@functools.wraps(func)` do in a decorator?**  
   Copies metadata (`__name__`, `__doc__`, annotations) from the original function onto the wrapper.
5. **What is the main advantage of a generator (`yield`) over returning a `list`?**  
   Lazy evaluation — yields one item at a time with constant memory instead of loading all elements into RAM.
6. **How do you delete an instance variable in Python?**  
   Inside the class with `del self.attr` or outside with `del obj.attr`.
7. **In multiple inheritance, how does Python decide which parent method runs first?**  
   Using C3 Linearization Method Resolution Order (**MRO**), inspectable via `ClassName.mro()`.
8. **Why pass `newline=""` when opening CSV files in Python on Windows?**  
   Prevents `csv.writer` from inserting extra blank rows due to double `\r\n` translation.
9. **When does the `else` block in `try-except-else-finally` run?**  
   Only if the `try` block completes with **no exceptions**. `finally` runs *always*.
10. **What happens if you put a `return` statement inside `finally`?**  
    It silently overrides and suppresses any active exception or earlier `return` value — avoid returning from `finally`.
