"""
Chapter 4 - Functions: Python 'itertools' Module
================================================
Demonstrates fast, memory-efficient iterator building blocks from Python's
standard library 'itertools' module:
1. Infinite Iterators     - count(), cycle(), repeat() (sliced safely via islice)
2. Combinatoric Iterators - product(), permutations(), combinations()
3. Accumulating & Merging - accumulate(), chain(), zip_longest()
4. Filtering & Partition  - compress(), dropwhile(), takewhile(), filterfalse()
5. Grouping Sorted Data   - groupby() (including sorting requirement!)
6. Practical Example      - Tournament Match Scheduler & Running Balance Ledger

Author: Alok Choudhary
Repository: python-learning-journey
"""

import itertools
import operator


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Infinite Iterators (Safely Bounded with islice)
# ----------------------------------------------------------------------
section("1. Infinite Iterators: count, cycle, repeat + islice")

# count(start, step): infinite arithmetic sequence
even_ids = list(itertools.islice(itertools.count(start=100, step=2), 5))
print(f"count(100, 2) first 5  : {even_ids}")

# cycle(iterable): repeats sequence endlessly (useful for round-robin)
shifts = list(itertools.islice(itertools.cycle(["Morning", "Evening", "Night"]), 7))
print(f"cycle() 7-day schedule : {shifts}")

# repeat(elem, times): yields exact item fixed number of times
zeros = list(itertools.repeat("PENDING", 4))
print(f"repeat('PENDING', 4)   : {zeros}")


# ----------------------------------------------------------------------
# 2. Combinatoric Iterators: product, permutations, combinations
# ----------------------------------------------------------------------
section("2. Combinatoric Iterators: Cartesian Product, Permutations & Combinations")

# product(): Cartesian product (replaces nested for loops)
sizes = ["M", "L"]
colors = ["Black", "Blue"]
variants = list(itertools.product(sizes, colors))
print(f"T-shirt variants (product)   : {variants}")

# permutations(): Order matters
runners = ["Alok", "Priya", "Ravi"]
podiums = list(itertools.permutations(runners, 2))
print(f"Top-2 podiums (permutations) : {podiums}")

# combinations(): Order does NOT matter
teams = list(itertools.combinations(["A", "B", "C", "D"], 2))
print(f"2-player pairs (combinations): {teams}")


# ----------------------------------------------------------------------
# 3. Accumulate, Chain & zip_longest
# ----------------------------------------------------------------------
section("3. accumulate(), chain() & zip_longest()")

transactions = [1000, -250, -100, 500, -300]
running_balance = list(itertools.accumulate(transactions))
print(f"Transactions    : {transactions}")
print(f"Running balance : {running_balance}")

running_max = list(itertools.accumulate([12, 45, 23, 67, 50], max))
print(f"Running peak    : {running_max}")

running_prod = list(itertools.accumulate([1, 2, 3, 4, 5], operator.mul))
print(f"Factorials (1-5): {running_prod}")

# chain(): Flatten multiple iterables lazily into one stream
nested = [[1, 2], [3, 4], [5]]
print(f"chain.from_iterable(): {list(itertools.chain.from_iterable(nested))}")

# zip_longest(): Zip unevenly sized sequences cleanly
names = ["Alok", "Priya", "Ravi"]
scores = [95, 88]
paired = list(itertools.zip_longest(names, scores, fillvalue="Absent"))
print(f"zip_longest()        : {paired}")


# ----------------------------------------------------------------------
# 4. Filtering Tools: compress, takewhile, dropwhile
# ----------------------------------------------------------------------
section("4. compress(), takewhile() & dropwhile()")

modules = ["Auth", "Payments", "Analytics", "Notifications"]
enabled_flags = [True, False, True, False]
active = list(itertools.compress(modules, enabled_flags))
print(f"Enabled modules (compress): {active}")

temps = [18, 21, 24, 31, 28, 19]
below_30_prefix = list(itertools.takewhile(lambda t: t < 30, temps))
after_spike = list(itertools.dropwhile(lambda t: t < 30, temps))
print(f"takewhile(<30) prefix : {below_30_prefix}")
print(f"dropwhile(<30) suffix : {after_spike}")


# ----------------------------------------------------------------------
# 5. Grouping Consecutive Keys with groupby()
# ----------------------------------------------------------------------
section("5. Grouping Records with groupby() (Sort First!)")

records = [
    {"name": "Alok", "dept": "CSE"},
    {"name": "Priya", "dept": "ECE"},
    {"name": "Ravi", "dept": "CSE"},
    {"name": "Nisha", "dept": "ECE"},
]

# IMPORTANT: groupby() ONLY groups consecutive equal keys, so sort first!
sorted_records = sorted(records, key=lambda r: r["dept"])
for dept, group in itertools.groupby(sorted_records, key=lambda r: r["dept"]):
    members = [member["name"] for member in group]
    print(f"  Department {dept}: {members}")

print("\nAll itertools demonstrations executed successfully!")
