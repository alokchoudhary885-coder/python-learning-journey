# Advanced Exception Handling, Assertions & Context Managers in Python

Once you understand basic `try-except-else-finally` blocks, production Python applications require **clean error propagation**, **diagnostic tracebacks**, **internal invariant checks (`assert`)**, and **guaranteed resource cleanup (`with` Context Managers)**.

---

## 1. Definition & Core Concepts

- **Exception Chaining (`raise ... from ...`):** Linking a high-level custom exception to the low-level root cause (`__cause__`) so debugging preserves the complete failure story.
- **Re-raising (`raise`):** Catching an exception temporarily to log or clean up, then letting the exact same exception continue propagating to the caller.
- **Assertions (`assert`):** Sanity checks that verify conditions a programmer assumes must *always* be true during development/testing.
- **Context Managers (`__enter__` / `__exit__`):** Objects designed for the `with` statement that automatically set up resources and guarantee teardown even if an exception occurs.

---

## 2. Why Advanced Exception Patterns Matter

- **Cleaner APIs:** Converting confusing low-level errors (`KeyError`, `ValueError`) into meaningful domain errors (`ConfigurationError`, `InvalidPINError`).
- **Zero Resource Leaks:** Even if your code crashes halfway, custom context managers guarantee locks, files, or database transactions roll back and close.
- **Faster Debugging:** Using `traceback` logging and explicit exception causes reveals *both* where business logic failed and the exact root cause.

---

## 3. Built-in Exceptions Quick Reference Table

| Exception | When It Occurs | Example Trigger |
|---|---|---|
| `ValueError` | Right type, invalid value | `int("abc")` |
| `TypeError` | Operation applied to wrong data type | `"Age: " + 21` |
| `KeyError` | Dictionary key does not exist | `{"a": 1}["b"]` |
| `IndexError` | Sequence index out of range | `[1, 2, 3][10]` |
| `AttributeError` | Object lacks the accessed attribute/method | `(10).append(5)` |
| `ZeroDivisionError` | Dividing or modulo by zero | `10 / 0` |
| `FileNotFoundError` | Trying to open a non-existent file in `'r'` mode | `open("missing.txt")` |
| `AssertionError` | An `assert condition` evaluates to `False` | `assert x > 0` |

---

## 4. Syntax & Patterns

### A. Exception Chaining (`raise ... from ...`)
```python
try:
    port = int(raw_port)
except ValueError as err:
    raise ConfigurationError("Invalid PORT config") from err
```

### B. Hiding Internal Traceback (`raise ... from None`)
```python
try:
    return db[user_id]
except KeyError:
    raise UserNotFoundError(f"User {user_id} missing") from None
```

### C. Assertions
```python
assert len(items) > 0, "Items list cannot be empty"
```

### D. Custom Context Manager (Class vs Decorator)
```python
from contextlib import contextmanager

# Approach 1: Class-based
class ResourceGuard:
    def __enter__(self):
        return self
    def __exit__(self, exc_type, exc_val, exc_tb):
        # Return False to propagate exceptions, True to suppress them
        return False

# Approach 2: @contextmanager decorator
@contextmanager
def managed_step(name):
    print(f"Start {name}")
    try:
        yield
    finally:
        print(f"Cleanup {name}")
```

---

## 5. Expected Output (`advanced_exception_handling.py`)

```text
======================================================================
  1. COMMON BUILT-IN EXCEPTION TYPES
======================================================================
  [ValueError       ] Caught ValueError: invalid literal for int() with base 10: 'not_a_number'
  [TypeError        ] Caught TypeError: can only concatenate str (not "int") to str
  [KeyError         ] Caught KeyError: 'grade'
  [IndexError       ] Caught IndexError: list index out of range
  [AttributeError   ] Caught AttributeError: 'int' object has no attribute 'append'
  [ZeroDivisionError] Caught ZeroDivisionError: division by zero

======================================================================
  2. EXPLICIT EXCEPTION CHAINING (RAISE ... FROM ...)
======================================================================
Domain Error : Invalid server PORT setting: 'abc'
Root Cause   : ValueError -> invalid literal for int() with base 10: 'abc'
...
```

---

## 6. Explanation of Key Mechanics

1. **`__cause__` vs `__context__`:**
   - When you raise an exception *inside* an `except` block directly (`raise NewError()`), Python sets `__context__` automatically.
   - When you write `raise NewError() from old_err`, Python explicitly sets `__cause__ = old_err` so developers know it was intentionally translated.
   - Writing `from None` sets `__suppress_context__ = True` so callers only see the clean domain message.
2. **Why `assert` Is Not Input Validation:**
   - Running Python with optimization flags (`python -O script.py`) **disables all `assert` statements**! Therefore, always use `if ...: raise ValueError(...)` for user input, security, and business rules, and reserve `assert` strictly for internal programmer sanity checks.
3. **`__exit__` Return Value:**
   - Returning `False` (or `None`) from `__exit__` lets the exception continue bubbling up after cleanup. Returning `True` swallows the exception completely (use with extreme caution).

---

## 7. Important Points & Best Practices

1. **Always catch the narrowest exception type possible** (avoid generic `except Exception:` unless logging at top boundaries).
2. **Use `raise` with no arguments inside `except`** to re-raise without losing the original stack trace.
3. **Never put `return`, `break`, or `continue` inside `finally`:** It silently swallows active exceptions raised in `try`/`except`!
4. **Use custom exception subclasses** grouped under one base app exception (e.g., `class AppError(Exception):`) so callers can catch all module errors easily.
5. **Prefer `with` context managers** over manual `try-finally` for files, locks, and connections.

---

## 8. Common Pitfalls & Mistakes

| Mistake | Why It Fails | Correct Fix |
|---|---|---|
| Using `assert` for password/balance checks | Skipped when Python runs with `-O` | Use `if cond: raise ValueError(...)` |
| `raise NewError(str(e))` without `from e` | Loses original stack trace link | Use `raise NewError(...) from e` |
| Writing `except Exception as e: raise e` | Resets traceback line to the `raise` line | Use bare `raise` |
| Returning inside `finally` | Silently cancels unhandled exceptions | Keep `finally` purely for cleanup |

---

## 9. Quick Revision Notes

- `raise B from A` -> Explicit cause chaining (`B.__cause__ == A`).
- `raise B from None` -> Suppresses noisy internal context.
- bare `raise` -> Re-raises active exception with original traceback intact.
- `assert expr, msg` -> Internal bug detector (disabled under `-O`).
- `__enter__` / `__exit__` (or `@contextmanager`) -> Guaranteed setup & cleanup pattern behind `with`.
- `traceback.format_exc()` -> Captures full traceback string for logging.

---

## 10. Practice Questions & Answers

### Q1: What is the difference between bare `raise` and `raise err` inside an `except` block?
**Answer:** Bare `raise` preserves the exact original stack trace pointing to the line where the error first occurred. `raise err` rewrites the traceback origin to the `raise err` line, hiding part of the original failure path.

### Q2: Why shouldn't `assert` be used to validate user inputs in production?
**Answer:** Because `assert` statements are completely stripped out when Python runs in optimized mode (`python -O`). Security or input checks written with `assert` would vanish in optimized builds.

### Q3: What happens if a `finally` block contains a `return` statement while an exception is propagating?
**Answer:** The `return` in `finally` overrides and discards the active exception! The caller receives the return value and never learns that an exception happened.

### Q4: How do you ensure a custom class works with the `with` statement?
**Answer:** Implement the Context Manager protocol by defining `__enter__(self)` and `__exit__(self, exc_type, exc_val, exc_tb)` on the class (or write a generator function decorated with `@contextlib.contextmanager`).

### Q5: Write a short custom exception hierarchy for an e-commerce app and chain a `KeyError` into a `ProductNotFoundError`.
```python
class StoreError(Exception):
    pass

class ProductNotFoundError(StoreError):
    pass

def get_price(catalog, sku):
    try:
        return catalog[sku]
    except KeyError as err:
        raise ProductNotFoundError(f"SKU '{sku}' does not exist") from err
```
