"""
Chapter 5 - Data Structures: Sorting, Timsort & Custom Key Functions
====================================================================
Demonstrates Python's sorting mechanics and key-function patterns:
1. sorted() (Returns New List) vs list.sort() (In-Place Mutation)
2. Descending Order (reverse=True) & Case-Insensitive String Sorting
3. Sorting Complex Structures with key=lambda (Tuples & Dictionaries)
4. Multi-Key Sorting & Mixed Ascending/Descending Ranks
5. Timsort Stability Guarantee (Preserving Original Relative Order)
6. Fast C-Level Keys: operator.itemgetter & operator.attrgetter
7. Practical Leaderboard & E-Commerce Product Catalog Sorter

Author: Alok Choudhary
Repository: python-learning-journey
"""

from operator import attrgetter, itemgetter


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. sorted() vs list.sort()
# ----------------------------------------------------------------------
section("1. sorted() vs list.sort()")

original = [42, 7, 19, 3, 88, 12]
new_sorted = sorted(original)
print(f"sorted(original)  : {new_sorted}")
print(f"original intact   : {original}")

# list.sort() mutates in place and returns None!
copy_list = original.copy()
ret_val = copy_list.sort(reverse=True)
print(f"After .sort(reverse=True) -> list: {copy_list}, return value: {ret_val}")

# Works on ANY iterable (tuples, strings, dicts)
print(f"sorted('python')  : {sorted('python')}")


# ----------------------------------------------------------------------
# 2. Case-Insensitive & Length Sorting
# ----------------------------------------------------------------------
section("2. String Key Functions (str.lower, len)")

words = ["Python", "banana", "Apple", "kiwi", "Cherry"]
print(f"Default ASCII sort (uppercase before lowercase!): {sorted(words)}")
print(f"Case-insensitive (key=str.lower)                : {sorted(words, key=str.lower)}")
print(f"By word length (key=len)                        : {sorted(words, key=len)}")


# ----------------------------------------------------------------------
# 3. Multi-Criteria & Mixed-Direction Sorting
# ----------------------------------------------------------------------
section("3. Multi-Key Sorting & Mixed Asc/Desc")

students = [
    {"name": "Alok", "branch": "CSE", "score": 92},
    {"name": "Ravi", "branch": "ECE", "score": 88},
    {"name": "Priya", "branch": "CSE", "score": 95},
    {"name": "Nisha", "branch": "ECE", "score": 88},
]

# Sort by: Highest score first (-score), then alphabetically by name (+name)
leaderboard = sorted(students, key=lambda s: (-s["score"], s["name"]))
print("Leaderboard (Highest score first, tie-break alphabetically):")
for rank, student in enumerate(leaderboard, start=1):
    print(f"  #{rank}: {student['name']:<6} ({student['branch']}) -> {student['score']}")


# ----------------------------------------------------------------------
# 4. Timsort Stability (Two-Pass Sort)
# ----------------------------------------------------------------------
section("4. Timsort Stability Proof")

# Sort secondary key first, then primary key — stability preserves ties!
by_name = sorted(students, key=lambda s: s["name"])
by_branch_then_name = sorted(by_name, key=lambda s: s["branch"])
print("Grouped by branch (sorted by name within each branch):")
for s in by_branch_then_name:
    print(f"  {s['branch']} - {s['name']} ({s['score']})")


# ----------------------------------------------------------------------
# 5. Faster Keys: operator.itemgetter & operator.attrgetter
# ----------------------------------------------------------------------
section("5. operator.itemgetter & attrgetter")

products = [
    ("Laptop", 65000, 4.7),
    ("Mouse", 800, 4.5),
    ("Keyboard", 2500, 4.8),
]
# itemgetter(1) extracts price at index 1 in C speed
by_price = sorted(products, key=itemgetter(1))
print(f"Cheapest to costliest: {by_price}")


class Task:
    def __init__(self, title: str, priority: int) -> None:
        self.title = title
        self.priority = priority

    def __repr__(self) -> str:
        return f"Task({self.title!r}, p={self.priority})"


tasks = [Task("Write Docs", 2), Task("Fix Prod Bug", 1), Task("Refactor", 3)]
print(f"Sorted by priority (attrgetter): {sorted(tasks, key=attrgetter('priority'))}")

print("\nAll Sorting & Key Function demonstrations executed successfully!")
