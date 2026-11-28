# Python Decorators: Complete Guide & Reference

A decorator is one of Python's most powerful, expressive, and idiomatic features. It allows developers to dynamically modify, extend, or monitor the behavior of functions or methods **without permanently modifying their source code**.

---

## 1. Definition & Core Concept

### What is a Decorator?
A **decorator** is a callable (usually a function) that takes another function as input, extends its behavior by wrapping it inside an internal closure function, and returns the modified wrapper function.

In Python:
- **Functions are First-Class Objects:** They can be passed as arguments, assigned to variables, returned from other functions, and stored inside data structures.
- **Higher-Order Functions:** Any function that accepts another function as an argument or returns a function is a higher-order function.
- The `@decorator` syntax is a clean **syntactic sugar** for:
  ```python
  def original_func():
      pass

  original_func = decorator(original_func)
  ```

---

## 2. Why Do We Need Decorators?

In real-world software engineering, application logic must adhere to the **DRY (Don't Repeat Yourself)** principle and **Single Responsibility Principle (SRP)**.

### Common Problems Without Decorators:
- **Scattered Logging:** Writing `print("Entering function...")` in 50 different functions.
- **Duplicated Timing Code:** Repeating `start = time.time()` and `end = time.time()` across every API endpoint.
- **Tightly Coupled Authentication:** Repeating permission and session checks inside every database query function.

### How Decorators Solve This:
Decorators encapsulate **cross-cutting concerns** into a single, reusable wrapper:
1. **Separation of Concerns:** Business logic stays pure, while telemetry, caching, security, and timing live in decorators.
2. **Reusability:** Apply the exact same logic across dozens of functions with a single `@` line.
3. **Non-Invasive:** The original function remains untouched and easy to unit test independently.

---

## 3. Syntax & Parameters

### Basic Decorator Syntax
```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        # 1. Code to run BEFORE original function
        result = func(*args, **kwargs)
        # 2. Code to run AFTER original function
        return result
    return wrapper

@my_decorator
def my_function(x, y):
    return x + y
```

### Decorator with Arguments Syntax
When a decorator needs custom configuration parameters (e.g., `@repeat(times=3)`), an extra outer factory function is required:
```python
def decorator_factory(param):
    def actual_decorator(func):
        def wrapper(*args, **kwargs):
            # Uses param and func
            return func(*args, **kwargs)
        return wrapper
    return actual_decorator

@decorator_factory("config_value")
def target_func():
    pass
```

---

## 4. Step-by-Step Practical Examples

### Example 1: Function Execution Timer
```python
import functools
import time

def time_it(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = (time.perf_counter() - start) * 1000
        print(f"[TIMER] {func.__name__} took {elapsed:.2f} ms")
        return result
    return wrapper

@time_it
def compute_sum(n):
    return sum(range(n))

compute_sum(100_000)
```

### Example 2: Call Logging with @functools.wraps
```python
import functools

def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling: {func.__name__} with args={args}, kwargs={kwargs}")
        return func(*args, **kwargs)
    return wrapper

@log_call
def add_user(name, role="user"):
    return f"Created {role}: {name}"

print(add_user("Alok", role="admin"))
```

### Example 3: Stacking Multiple Decorators
```python
def bold(func):
    @functools.wraps(func)
    def wrapper():
        return f"<b>{func()}</b>"
    return wrapper

def italic(func):
    @functools.wraps(func)
    def wrapper():
        return f"<i>{func()}</i>"
    return wrapper

@bold
@italic
def message():
    return "Hello Python"

# Equivalent to: bold(italic(message))
print(message())  # Output: <b><i>Hello Python</i></b>
```

---

## 5. Expected Output

When running `decorators.py`:
```text
======================================================================
  1. FUNCTIONS AS FIRST-CLASS CITIZENS
======================================================================
HELLO, ALOK!!!
hello, alok...

======================================================================
  2. BASIC DECORATOR MECHANISM
======================================================================
Calling manually decorated function:
[DECORATOR START] Preparing execution...
  -> Doing some core background work.
[DECORATOR END] Execution completed successfully.

Calling @my_boundary_decorator decorated function:
[DECORATOR START] Preparing execution...
  -> Doing another critical task with @ syntax sugar.
[DECORATOR END] Execution completed successfully.

======================================================================
  3. DECORATING FUNCTIONS WITH ARGUMENTS & RETURN VALUES
======================================================================
[MATH LOGGER] Calling calculate_rectangle_area with args=(12.5, 4.0), kwargs={}
[MATH LOGGER] Returned result: 50.0
[MATH LOGGER] Calling compute_power with args=(5,), kwargs={'exp': 3}
[MATH LOGGER] Returned result: 125

======================================================================
  4. PRESERVING METADATA WITH @FUNCTOOLS.WRAPS
======================================================================
Without @wraps -> Name: 'wrapper', Doc: 'This is the wrapper docstring.'
With @wraps    -> Name: 'square_good', Doc: 'Calculate square of number (with wraps).'

======================================================================
  5. PRACTICAL TIMER DECORATOR (@TIME_IT)
======================================================================
[TIMER] 'compute_sum_of_squares' executed in 1.4820 ms
Result for limit 50,000: 41667916675000

======================================================================
  6. PRACTICAL AUDIT LOGGING DECORATOR (@LOG_EXECUTION)
======================================================================
[AUDIT LOG] Entering: register_user('alok_coder', role='developer')
[AUDIT LOG] Exiting : register_user successfully -> {'user': 'alok_coder', 'status': 'active', 'role': 'developer'}

======================================================================
  7. ADVANCED: DECORATORS WITH ARGUMENTS (@REPEAT)
======================================================================
[REPEAT 1/3] Running send_ping...
  -> Ping response received from 192.168.1.10
[REPEAT 2/3] Running send_ping...
  -> Ping response received from 192.168.1.10
[REPEAT 3/3] Running send_ping...
  -> Ping response received from 192.168.1.10

======================================================================
  8. CHAINING MULTIPLE DECORATORS
======================================================================
Chained output: <b><i>ONLINE</i></b>

======================================================================
  9. REAL-WORLD ROLE-BASED AUTHORIZATION SIMULATION
======================================================================
[AUTH OK] User 'Alok' verified as 'admin'.
Result: Cache cleared successfully.
Caught expected authorization error: Access Denied: User 'Alok' has role 'admin', but 'superadmin' is required for delete_all_accounts.

All Decorator demonstrations executed successfully!
```

---

## 6. Detailed Explanation of Internal Mechanics

1. **Closures:**
   When a decorator returns `wrapper`, the inner function retains a lexical reference to `func` and any variables defined in its enclosing scope, even after the decorator function itself has finished running.
2. **Decorator Stacking Order:**
   ```python
   @decorator_one
   @decorator_two
   def func():
       pass
   ```
   This compiles into:
   `func = decorator_one(decorator_two(func))`
   Therefore, `decorator_two` wraps `func` first, and `decorator_one` wraps the result. When `func()` is invoked, `decorator_one` runs first, delegates down to `decorator_two`, which delegates to `func`.
3. **The Importance of `@functools.wraps`:**
   By default, when you wrap a function, the outer identifier gets replaced by `wrapper`. This means `func.__name__` becomes `"wrapper"`, and `func.__doc__` becomes the wrapper's docstring. Tools like documentation generators, debuggers, and inspection libraries break. `@functools.wraps(func)` copies `__name__`, `__doc__`, `__annotations__`, and `__module__` back to the wrapper.

---

## 7. Important Points & Best Practices

1. **Always use `functools.wraps`:** It takes only one extra line and prevents obscure metadata loss.
2. **Use `*args, **kwargs`:** Unless a decorator is explicitly restricted to a rigid signature, accepting arbitrary positional and keyword arguments ensures future compatibility.
3. **Always return the result:** A common beginner error is doing `func(*args, **kwargs)` without assigning and returning its result, causing the decorated function to return `None`.
4. **Keep wrappers lightweight:** Do not run heavy blocking operations inside a wrapper that runs on every function call.
5. **Preserve Exceptions:** If decorating with error handling, re-raise the exception (`raise`) unless the decorator is explicitly designed to suppress or handle it.

---

## 8. Common Pitfalls & Mistakes

| Pitfall | Problem | Correct Pattern |
|---|---|---|
| Forgetting `return result` | Decorated function returns `None` | `result = func(*args, **kwargs)` followed by `return result` |
| Missing `@functools.wraps` | Function loses its identity, name, and docstring | Annotate wrapper with `@functools.wraps(func)` |
| Missing `()` on decorator with args | Calling `@repeat` instead of `@repeat(3)` causes `TypeError` | Check if decorator takes parameters or is bare |
| Incorrect stacking order | Outer decorator expects formatted input from inner | Understand bottom-up wrapping, top-down execution |
| Hardcoding parameters in wrapper | Breaks when decorating functions with different signatures | Use `(*args, **kwargs)` |

---

## 9. Quick Revision Cheat Sheet

```python
import functools

# 1. Standard Decorator Pattern
def standard_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        # Pre-execution logic
        result = func(*args, **kwargs)
        # Post-execution logic
        return result
    return wrapper

# 2. Decorator With Arguments Pattern (3-tier factory)
def decorator_with_args(config):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            # Logic using config and func
            return func(*args, **kwargs)
        return wrapper
    return decorator
```

---

## 10. Practice Questions & Assignments with Solutions

### Q1: Write a `@count_calls` decorator that counts and prints how many times a decorated function has been invoked.
```python
import functools

def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        print(f"Function '{func.__name__}' has been called {wrapper.calls} time(s).")
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper

@count_calls
def ping():
    return "pong"

ping()  # 1 time(s)
ping()  # 2 time(s)
```

### Q2: Create a `@delay(seconds)` decorator that pauses execution for specified seconds before executing the function.
```python
import functools
import time

def delay(seconds):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            time.sleep(seconds)
            return func(*args, **kwargs)
        return wrapper
    return decorator

@delay(0.2)
def notify():
    return "Notification delivered!"
```

### Q3: Implement a `@memoize` (cache) decorator that stores results of expensive function calls for previously seen arguments.
```python
import functools

def memoize(func):
    cache = {}
    @functools.wraps(func)
    def wrapper(*args):
        if args not in cache:
            cache[args] = func(*args)
        return cache[args]
    return wrapper

@memoize
def fib(n):
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)

print(fib(30))  # Computed instantly with caching!
```

### Q4: Create a decorator `@validate_positive` that raises `ValueError` if any numerical argument passed to the function is negative.
```python
import functools

def validate_positive(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        for arg in args:
            if isinstance(arg, (int, float)) and arg < 0:
                raise ValueError(f"Argument {arg} must be positive!")
        for key, val in kwargs.items():
            if isinstance(val, (int, float)) and val < 0:
                raise ValueError(f"Keyword argument '{key}={val}' must be positive!")
        return func(*args, **kwargs)
    return wrapper

@validate_positive
def calculate_interest(principal, rate, time):
    return (principal * rate * time) / 100
```

### Q5: What is the difference between `@decorator` and `func = decorator(func)`?
**Answer:** There is zero functional difference. The `@decorator` syntax is simply syntactic sugar introduced in Python 2.4 (PEP 318) to make higher-order function decoration visually clear, readable, and declared at the point of definition rather than after the function body.
