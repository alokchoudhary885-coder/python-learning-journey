"""
Chapter 4 - Functions: Iterators & Generators in Python
======================================================
A comprehensive exploration of:
1. Iterable vs Iterator Protocol (iter(), next(), StopIteration)
2. Custom Iterator Class Implementation (__iter__, __next__)
3. Generator Functions & The 'yield' Keyword
4. State Suspension & Resume Mechanics
5. Memory Footprint Comparison: List vs Generator (sys.getsizeof)
6. Generator Expressions vs List Comprehensions
7. Infinite Sequences (Fibonacci stream with safe boundary)
8. Generator Data Pipeline (Unix-pipe style streaming log processor)
9. Generator Advanced Control: send(), close()

Author: Alok Choudhary
Repository: python-learning-journey
"""

import sys
import time
from typing import Generator, Iterator


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Iterable vs Iterator & The Python Iteration Protocol
# ----------------------------------------------------------------------
section("1. The Iteration Protocol: iter(), next(), StopIteration")

fruits = ["apple", "banana", "cherry"]

# An iterable has __iter__(). An iterator has BOTH __iter__() and __next__().
fruit_iterator = iter(fruits)
print(f"fruits is an Iterable: {hasattr(fruits, '__iter__')}")
print(f"fruit_iterator is an Iterator: {hasattr(fruit_iterator, '__next__')}")

print("\nStepping through fruit_iterator manually:")
print(f"Step 1: {next(fruit_iterator)}")
print(f"Step 2: {next(fruit_iterator)}")
print(f"Step 3: {next(fruit_iterator)}")

try:
    print(next(fruit_iterator))
except StopIteration:
    print("Caught StopIteration exception: Iterator is fully exhausted!")


# ----------------------------------------------------------------------
# 2. Building a Custom Iterator Class
# ----------------------------------------------------------------------
section("2. Custom Iterator Class: Countdown")

class Countdown:
    """A custom iterator that counts down from start to 1."""
    def __init__(self, start: int) -> None:
        self.current = start

    def __iter__(self) -> "Countdown":
        return self

    def __next__(self) -> int:
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value

print("Iterating over custom Countdown(5) with a for loop:")
for count in Countdown(5):
    print(f"  T-minus: {count}")
print("  Blast off! 🚀")


# ----------------------------------------------------------------------
# 3. Generator Functions & The 'yield' Keyword
# ----------------------------------------------------------------------
section("3. Generator Functions & 'yield' Keyword")

def simple_number_generator() -> Generator[int, None, None]:
    """Generates three numbers lazily."""
    print("  [GEN] Generating first value (10)...")
    yield 10
    print("  [GEN] Resuming and generating second value (20)...")
    yield 20
    print("  [GEN] Resuming and generating third value (30)...")
    yield 30
    print("  [GEN] Generator reached end.")

gen = simple_number_generator()
print(f"Created generator object: {gen}")

val1 = next(gen)
print(f"Main received: {val1}")

val2 = next(gen)
print(f"Main received: {val2}")

val3 = next(gen)
print(f"Main received: {val3}")


# ----------------------------------------------------------------------
# 4. Memory Profiling: List vs Generator
# ----------------------------------------------------------------------
section("4. Memory Footprint Comparison: List vs Generator")

LIMIT = 100_000

# 1. Full materialization (List in RAM)
full_list = [i for i in range(LIMIT)]
list_memory_bytes = sys.getsizeof(full_list)

# 2. Lazy evaluation (Generator expression)
lazy_gen = (i for i in range(LIMIT))
gen_memory_bytes = sys.getsizeof(lazy_gen)

print(f"Items to process           : {LIMIT:,}")
print(f"Memory taken by List (RAM) : {list_memory_bytes:,} bytes (~{list_memory_bytes / 1024:.1f} KB)")
print(f"Memory taken by Generator  : {gen_memory_bytes:,} bytes (~{gen_memory_bytes / 1024:.2f} KB)")
print(f"Memory Saved               : {((list_memory_bytes - gen_memory_bytes) / list_memory_bytes) * 100:.2f}% reduction!")


# ----------------------------------------------------------------------
# 5. Generator Expressions
# ----------------------------------------------------------------------
section("5. Generator Expressions vs List Comprehensions")

# Square only even numbers using a generator expression
even_squares_gen = (x ** 2 for x in range(10) if x % 2 == 0)

print(f"Generator expression object: {even_squares_gen}")
print("Consuming elements on-demand:")
for item in even_squares_gen:
    print(f"  Square: {item}", end=" ")
print()


# ----------------------------------------------------------------------
# 6. Infinite Sequence Generation (Fibonacci Stream)
# ----------------------------------------------------------------------
section("6. Infinite Sequences: Fibonacci Stream")

def infinite_fibonacci() -> Generator[int, None, None]:
    """Generates an infinite sequence of Fibonacci numbers on demand."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

fib_stream = infinite_fibonacci()
first_10_fib = [next(fib_stream) for _ in range(10)]
print(f"First 10 Fibonacci numbers from infinite generator: {first_10_fib}")

# Pull 5 more numbers from the same ongoing generator
next_5_fib = [next(fib_stream) for _ in range(5)]
print(f"Next 5 Fibonacci numbers from stream: {next_5_fib}")


# ----------------------------------------------------------------------
# 7. Generator Pipelines: Multi-Stage Streaming Data Processing
# ----------------------------------------------------------------------
section("7. Generator Pipelines (Unix-Pipe Style Processing)")

raw_web_logs = [
    "2026-11-28 10:00:01 INFO User login: user_id=101",
    "2026-11-28 10:00:05 ERROR Database connection timeout on port 5432",
    "2026-11-28 10:00:08 DEBUG Cache hit for user_id=101",
    "2026-11-28 10:00:12 ERROR Payment gateway unreachable: status=503",
    "2026-11-28 10:00:15 INFO User logout: user_id=101",
    "2026-11-28 10:00:19 ERROR Out of memory exception during batch report",
]

# Stage 1: Line producer generator
def stream_log_lines(logs: list[str]) -> Generator[str, None, None]:
    for line in logs:
        yield line

# Stage 2: Filter generator (Errors only)
def filter_errors(lines: Iterator[str]) -> Generator[str, None, None]:
    for line in lines:
        if "ERROR" in line:
            yield line

# Stage 3: Transformer generator (Extract timestamp & message)
def parse_error_details(error_lines: Iterator[str]) -> Generator[dict[str, str], None, None]:
    for line in error_lines:
        parts = line.split(" ERROR ")
        yield {"timestamp": parts[0], "error_message": parts[1]}

# Chaining the pipeline (lazy, zero extra list allocations!)
pipeline = parse_error_details(filter_errors(stream_log_lines(raw_web_logs)))

print("Parsed Error Stream:")
for idx, error_record in enumerate(pipeline, start=1):
    print(f"  [{idx}] Time: {error_record['timestamp']} | Message: {error_record['error_message']}")


# ----------------------------------------------------------------------
# 8. Advanced Generator Control: send() and close()
# ----------------------------------------------------------------------
section("8. Advanced Generator Features: send() & close()")

def running_averager() -> Generator[float, float, None]:
    """A coroutine-style generator calculating running cumulative average."""
    total = 0.0
    count = 0
    average = 0.0
    while True:
        # value is passed in via generator.send(val)
        val = yield average
        total += val
        count += 1
        average = total / count

avg_gen = running_averager()
# Prime the generator by advancing to first yield
next(avg_gen)

print(f"Sent 10.0 -> Running Average: {avg_gen.send(10.0)}")
print(f"Sent 20.0 -> Running Average: {avg_gen.send(20.0)}")
print(f"Sent 30.0 -> Running Average: {avg_gen.send(30.0)}")
print(f"Sent 40.0 -> Running Average: {avg_gen.send(40.0)}")

# Closing the generator cleanly
avg_gen.close()
print("Generator closed successfully.")

print("\nAll Iterator and Generator demonstrations executed successfully!")
