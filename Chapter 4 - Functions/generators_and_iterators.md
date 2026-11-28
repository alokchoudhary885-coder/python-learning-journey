# Python Iterators & Generators: Complete Guide & Reference

Python's **Iterator Protocol** and **Generators** are foundational to writing high-performance, memory-efficient, and elegant Python code. They power every `for` loop, list comprehension, and large-scale data processing pipeline.

---

## 1. Definition & Core Concept

### Iterable vs. Iterator
| Concept | Definition | Required Dunder Methods | Example |
|---|---|---|---|
| **Iterable** | An object capable of returning its members one at a time. | `__iter__()` | `list`, `str`, `tuple`, `dict`, `set` |
| **Iterator** | A stateful stream object that yields successive elements via `next()`. | `__iter__()` and `__next__()` | `iter(list)`, generator objects, file objects |

### What is a Generator?
A **generator** is a special type of iterator created using either:
1. **A generator function:** A function containing at least one `yield` statement.
2. **A generator expression:** A comprehension enclosed in parentheses `(x for x in iterable)`.

When a generator function is called, it does **not** execute immediately. Instead, it returns a generator object. Each call to `next()` executes code until it hits a `yield` statement, returns that value, and **suspends its execution state** (local variables and instruction pointer) until the next request.

---

## 2. Why Do We Need Iterators & Generators?

### The Memory Bottleneck of Lists
When processing large datasets (e.g., 10 million log lines, a 5 GB CSV file, or infinite real-time sensor streams), loading everything into a Python `list` causes high memory consumption or an `OutOfMemoryError` (OOM).

### The Generator Advantage:
1. **Lazy Evaluation:** Values are generated strictly on-demand ("just in time"), not stored in memory up front.
2. **Minimal Memory Overhead:** A generator processing 10 billion integers takes the same tiny amount of RAM (~104 bytes) as one processing 10 integers.
3. **Infinite Data Streams:** Generators can model unbounded streams like Fibonacci numbers, stock tickers, or unique IDs.
4. **Pipelining:** Multiple generators can be chained together like Unix pipes (`cat | grep | awk`), creating streaming data processing pipelines.

---

## 3. Syntax & Parameters

### Generator Function Syntax
```python
def my_generator(limit):
    current = 0
    while current < limit:
        yield current
        current += 1
```

### Generator Expression Syntax
```python
# List comprehension (eager, allocates entire list in RAM)
numbers_list = [x * 2 for x in range(10)]

# Generator expression (lazy, calculates on demand)
numbers_gen = (x * 2 for x in range(10))
```

### Custom Iterator Class Protocol
```python
class CustomIterator:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self  # Iterator must return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        val = self.current
        self.current += 1
        return val
```

---

## 4. Step-by-Step Practical Examples

### Example 1: Infinite Fibonacci Stream
```python
def fibonacci_stream():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib = fibonacci_stream()
first_six = [next(fib) for _ in range(6)]
print(first_six)  # [0, 1, 1, 2, 3, 5]
```

### Example 2: Streaming Data Pipeline
```python
# Stage 1: Line Reader
def read_lines(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()

# Stage 2: Filter Errors
def filter_errors(lines):
    for line in lines:
        if "ERROR" in line:
            yield line

# Stage 3: Uppercase
def format_lines(lines):
    for line in lines:
        yield line.upper()

# Chaining stages
# pipeline = format_lines(filter_errors(read_lines("app.log")))
```

### Example 3: Coroutine with `.send()`
```python
def cumulative_tracker():
    total = 0
    while True:
        val = yield total
        total += val

tracker = cumulative_tracker()
next(tracker)  # Prime
print(tracker.send(10))  # 10
print(tracker.send(25))  # 35
```

---

## 5. Expected Output

When running `generators_and_iterators.py`:
```text
======================================================================
  1. THE ITERATION PROTOCOL: ITER(), NEXT(), STOPITERATION
======================================================================
fruits is an Iterable: True
fruit_iterator is an Iterator: True

Stepping through fruit_iterator manually:
Step 1: apple
Step 2: banana
Step 3: cherry
Caught StopIteration exception: Iterator is fully exhausted!

======================================================================
  2. CUSTOM ITERATOR CLASS: COUNTDOWN
======================================================================
Iterating over custom Countdown(5) with a for loop:
  T-minus: 5
  T-minus: 4
  T-minus: 3
  T-minus: 2
  T-minus: 1
  Blast off! 🚀

======================================================================
  3. GENERATOR FUNCTIONS & 'YIELD' KEYWORD
======================================================================
Created generator object: <generator object simple_number_generator at 0x...>
  [GEN] Generating first value (10)...
Main received: 10
  [GEN] Resuming and generating second value (20)...
Main received: 20
  [GEN] Resuming and generating third value (30)...
Main received: 30

======================================================================
  4. MEMORY FOOTPRINT COMPARISON: LIST VS GENERATOR
======================================================================
Items to process           : 100,000
Memory taken by List (RAM) : 800,984 bytes (~782.2 KB)
Memory taken by Generator  : 104 bytes (~0.10 KB)
Memory Saved               : 99.99% reduction!

======================================================================
  5. GENERATOR EXPRESSIONS VS LIST COMPREHENSIONS
======================================================================
Generator expression object: <generator object <genexpr> at 0x...>
Consuming elements on-demand:
  Square: 0   Square: 4   Square: 16   Square: 36   Square: 64 

======================================================================
  6. INFINITE SEQUENCES: FIBONACCI STREAM
======================================================================
First 10 Fibonacci numbers from infinite generator: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
Next 5 Fibonacci numbers from stream: [55, 89, 144, 233, 377]

======================================================================
  7. GENERATOR PIPELINES (UNIX-PIPE STYLE PROCESSING)
======================================================================
Parsed Error Stream:
  [1] Time: 2026-11-28 10:00:05 | Message: Database connection timeout on port 5432
  [2] Time: 2026-11-28 10:00:12 | Message: Payment gateway unreachable: status=503
  [3] Time: 2026-11-28 10:00:19 | Message: Out of memory exception during batch report

======================================================================
  8. ADVANCED GENERATOR FEATURES: SEND() & CLOSE()
======================================================================
Sent 10.0 -> Running Average: 10.0
Sent 20.0 -> Running Average: 15.0
Sent 30.0 -> Running Average: 20.0
Sent 40.0 -> Running Average: 25.0
Generator closed successfully.

All Iterator and Generator demonstrations executed successfully!
```

---

## 6. Detailed Explanation of Internal Mechanics

1. **State Preservation Across Yields:**
   When a function contains `yield`, Python flags its code object with `CO_GENERATOR`. Instead of standard stack frame deallocation on `return`, the generator frame remains alive in memory, preserving all local variables, register state, and instruction pointer.
2. **The Exhaustion Phenomenon:**
   An iterator can only be traversed **once**. Once exhausted (raising `StopIteration`), calling `next()` again continues to raise `StopIteration`. To iterate again, a new iterator must be created.
3. **How `for` loops work under the hood:**
   ```python
   for item in iterable:
       # body
   ```
   Is mechanically equivalent to:
   ```python
   _iter = iter(iterable)
   while True:
       try:
           item = next(_iter)
       except StopIteration:
           break
       # body
   ```

---

## 7. Important Points & Best Practices

1. **Use Generators for Large or Unbounded Data:** Never load multi-gigabyte files into a single list with `f.readlines()`; use `for line in f:` (which is a native line generator).
2. **Do Not Index Generators:** Generators do not support indexing (`gen[0]`) or slicing (`gen[1:5]`). Use `itertools.islice()` instead.
3. **Remember Single-Pass Exhaustion:** If you need to access values multiple times, convert the generator to a `list(gen)` or use `itertools.tee()`.
4. **Prefer Generator Expressions:** When passing intermediate results to functions like `sum()`, `max()`, `min()`, or `any()`, use generator expressions without extra brackets:
   ```python
   total = sum(x * x for x in range(1000))  # Good (Memory efficient)
   total = sum([x * x for x in range(1000)])  # Wasteful (Allocates list)
   ```

---

## 8. Common Pitfalls & Mistakes

| Pitfall | Cause | Solution |
|---|---|---|
| Re-iterating exhausted generator | Calling loop on already consumed generator | Create a new generator instance |
| Using `len(gen)` | Generators have unknown length prior to exhaustion | Use `sum(1 for _ in gen)` or convert to list if bounded |
| Attempting index access `gen[3]` | Generators only yield forward sequentially | Use `itertools.islice` or loop |
| Forgetting to prime coroutines with `next()` before `.send()` | Sending data to unstarted generator | Call `next(gen)` or `gen.send(None)` once first |
| Infinite loop without break on infinite generator | Iterating over infinite generator without exit condition | Bound with counter, `islice`, or `break` |

---

## 9. Quick Revision Cheat Sheet

- **Iterable:** Has `__iter__()`. Can be looped over.
- **Iterator:** Has `__iter__()` and `__next__()`. Stateful, exhausts after single pass.
- **Generator:** Function with `yield` or `(expr for x in iterable)`. Suspends state between yields.
- **`iter(obj)`:** Calls `obj.__iter__()`.
- **`next(it)`:** Calls `it.__next__()`. Raises `StopIteration` when finished.
- **`gen.send(value)`:** Resumes generator and sends value into `yield` expression.
- **`gen.close()`:** Terminates generator by raising `GeneratorExit`.

---

## 10. Practice Questions & Assignments with Solutions

### Q1: Write a generator `char_range(start, end)` that behaves like `range()` but for alphabet characters (e.g., `'a'` to `'e'`).
```python
def char_range(start: str, end: str):
    start_code = ord(start)
    end_code = ord(end)
    for code in range(start_code, end_code + 1):
        yield chr(code)

print(list(char_range('a', 'e')))  # ['a', 'b', 'c', 'd', 'e']
```

### Q2: Write a generator `chunk_list(data, chunk_size)` that yields slices of a list of length `chunk_size`.
```python
def chunk_list(data: list, chunk_size: int):
    for i in range(0, len(data), chunk_size):
        yield data[i:i + chunk_size]

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
for chunk in chunk_list(numbers, 3):
    print(chunk)
# [1, 2, 3]
# [4, 5, 6]
# [7, 8]
```

### Q3: How do you read a huge 10 GB file line by line without running out of memory in Python?
```python
def process_large_file(filepath: str):
    # Python file objects are iterators that yield one line at a time
    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            # Each line is read on demand and garbage collected
            if "CRITICAL" in line:
                yield line.strip()
```

### Q4: Create a custom iterator class `EvenNumbers` that yields even numbers up to a given maximum.
```python
class EvenNumbers:
    def __init__(self, maximum: int):
        self.maximum = maximum
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.maximum:
            raise StopIteration
        val = self.current
        self.current += 2
        return val

print(list(EvenNumbers(10)))  # [0, 2, 4, 6, 8, 10]
```

### Q5: What happens if a generator function uses both `yield` and `return`?
**Answer:** In Python 3, a `return` statement in a generator terminates the generator. If `return value` is provided, that value is attached to the `StopIteration(value)` exception, which can be captured when handling the exception or caught in a sub-generator using `yield from`.
