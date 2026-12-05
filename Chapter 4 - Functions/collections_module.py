"""
Chapter 4 - Functions: Python 'collections' Module
==================================================
Demonstrates specialized, high-performance container datatypes from
Python's built-in 'collections' module:
1. Counter       - Fast frequency counting & most_common() ranking
2. defaultdict   - Dictionaries with automatic default factory values
3. namedtuple    - Lightweight, immutable record classes with field names
4. deque         - Double-ended queue with O(1) append/pop at both ends
5. ChainMap      - Layered dictionary lookup (e.g., CLI > Env > Defaults)
6. Practical     - Log Level Analyzer & Browser History Navigation

Author: Alok Choudhary
Repository: python-learning-journey
"""

from collections import ChainMap, Counter, defaultdict, deque, namedtuple


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Counter: Effortless Frequency Counting
# ----------------------------------------------------------------------
section("1. Counter - Frequency Counting & Top-K Elements")

skills = [
    "python", "sql", "python", "numpy", "git",
    "python", "oop", "sql", "numpy", "python",
]
freq = Counter(skills)
print(f"Skill counts       : {freq}")
print(f"Top 2 most common  : {freq.most_common(2)}")
print(f"Count of 'java'    : {freq['java']} (missing keys return 0, no KeyError!)")

# Counter arithmetic (+, -)
morning_orders = Counter({"coffee": 5, "tea": 3})
evening_orders = Counter({"coffee": 4, "juice": 2})
print(f"Total daily orders : {morning_orders + evening_orders}")


# ----------------------------------------------------------------------
# 2. defaultdict: Grouping Without KeyError
# ----------------------------------------------------------------------
section("2. defaultdict - Grouping Data Without Boilerplate")

students = [
    ("CSE", "Alok"),
    ("ECE", "Priya"),
    ("CSE", "Siddharth"),
    ("IT", "Nisha"),
    ("CSE", "Ravi"),
    ("ECE", "Rohan"),
]

# Regular dict requires checking `if branch not in groups:` first.
# defaultdict(list) automatically creates an empty list on missing access.
by_branch: defaultdict[str, list[str]] = defaultdict(list)
for branch, name in students:
    by_branch[branch].append(name)

print("Students grouped by branch:")
for branch, names in sorted(by_branch.items()):
    print(f"  {branch}: {names}")


# ----------------------------------------------------------------------
# 3. namedtuple: Readable Tuple Records
# ----------------------------------------------------------------------
section("3. namedtuple - Self-Documenting Immutable Records")

Book = namedtuple("Book", ["title", "author", "pages", "price"])
book1 = Book("Python Crash Course", "Eric Matthes", 544, 499.0)

print(f"Record         : {book1}")
print(f"Title (by name): {book1.title} | Price: Rs. {book1.price}")
print(f"Index access   : book1[1] = {book1[1]}")
# Immutable just like tuple; _replace returns a modified copy
discounted_book = book1._replace(price=399.0)
print(f"Discounted copy: {discounted_book}")


# ----------------------------------------------------------------------
# 4. deque: Fast Double-Ended Queue & Bounded History
# ----------------------------------------------------------------------
section("4. deque - O(1) Left/Right Operations & Sliding Window")

task_queue: deque[str] = deque(["build", "test"])
task_queue.append("deploy")        # Right side O(1)
task_queue.appendleft("lint")      # Left side O(1) — list.insert(0) is O(n)!
print(f"Queue after appends : {list(task_queue)}")

first = task_queue.popleft()
last = task_queue.pop()
print(f"Popped left='{first}', right='{last}' -> remaining: {list(task_queue)}")

# Bounded deque (maxlen) automatically drops oldest items
recent_pages: deque[str] = deque(maxlen=3)
for page in ["home", "docs", "chapter4", "chapter7", "quiz"]:
    recent_pages.append(page)
print(f"Last 3 visited pages (maxlen=3): {list(recent_pages)}")


# ----------------------------------------------------------------------
# 5. ChainMap: Layered Configuration Precedence
# ----------------------------------------------------------------------
section("5. ChainMap - Layered Config Lookup")

defaults = {"theme": "light", "timeout": 30, "retries": 3}
env_config = {"timeout": 60}
cli_flags = {"theme": "dark"}

# Precedence: cli_flags -> env_config -> defaults
app_config = ChainMap(cli_flags, env_config, defaults)
print(f"Effective theme   : {app_config['theme']}")    # From cli_flags
print(f"Effective timeout : {app_config['timeout']}")  # From env_config
print(f"Effective retries : {app_config['retries']}")  # Falls back to defaults


# ----------------------------------------------------------------------
# 6. Practical Mini-Example: Server Log Analyzer
# ----------------------------------------------------------------------
section("6. Practical Analyzer: Counter + defaultdict Together")

logs = [
    ("INFO", "/home"), ("ERROR", "/checkout"), ("INFO", "/docs"),
    ("ERROR", "/checkout"), ("WARNING", "/login"), ("ERROR", "/payment"),
]

level_counts = Counter(level for level, _ in logs)
routes_by_level: defaultdict[str, list[str]] = defaultdict(list)
for level, route in logs:
    routes_by_level[level].append(route)

print(f"Level Summary   : {dict(level_counts)}")
print(f"Error Endpoints : {routes_by_level['ERROR']}")
print("\nAll collections module demonstrations executed successfully!")
