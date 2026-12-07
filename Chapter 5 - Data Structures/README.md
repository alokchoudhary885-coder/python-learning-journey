# Chapter 5 - Data Structures & Collections in Python

This chapter covers Python's built-in data structures (Lists, Tuples, Sets, and Dictionaries), their performance trade-offs, and practical manipulation patterns.

## Topics Covered
- Lists: Creation, Indexing, Slicing, and Mutability
- List Methods: `append`, `extend`, `insert`, `pop`, `remove`, `sort`, `reverse`
- Tuples: Immutability, packing, and unpacking
- Sets: Unordered unique collections and mathematical set operations
- Dictionaries: Key-value mapping and hash tables
- Strings: Immutability, slicing, cleaning/search methods, f-string formatting, and algorithms (`string_methods.py`)
- Sorting & Key Functions: `sorted()` vs `.sort()`, Timsort stability, multi-key sorting, `itemgetter`/`attrgetter` (`sorting_and_key_functions.py`)
- Comprehensions: List, Dictionary, Set, Generator expressions, nested flattening, and ternary filtering

## Files in this Chapter
- `list_operations.py`: Comprehensive runnable examples of indexing, slicing, methods, and comprehensions.
- `lists_in_python.md`: 10-section study notes on Python Lists with methods tables, memory rules, and practice questions.
- `tuple_operations.py`: Demonstration of tuple creation, immutability, packing/unpacking, and hashable keys.
- `tuples_in_python.md`: 10-section study notes on Python Tuples, single-element comma trap, and list vs tuple comparison.
- `set_operations.py`: Set creation, empty set trap, add/discard/remove, union, intersection, difference, and frozenset.
- `sets_in_python.md`: 10-section study notes on Python Sets, $O(1)$ membership testing, and set math operations.
- `dict_operations.py`: Dictionary operations, safe `.get()`, methods (`keys`, `values`, `items`, `update`), comprehensions, and nested JSON-like records.
- `dictionaries_in_python.md`: 10-section study notes on Python Dictionaries, hash tables, $O(1)$ search, and methods reference.
- `string_methods.py`: Runnable demo covering slicing, immutability, whitespace/case cleanup, `split`/`join`, `removesuffix`, f-string alignment, palindromes, and slug generation.
- `string_methods.md`: 10-section study notes on Python strings, `.strip` vs `.removesuffix` trap, and practice Q&As.
- `sorting_and_key_functions.py`: Demonstrates `sorted()` vs `.sort()`, Timsort stability, multi-column sorting, and `operator.itemgetter`/`attrgetter`.
- `sorting_and_key_functions.md`: Study guide covering Timsort stability, ASCII sorting traps, key extractors, and practice Q&As.
- `comprehensions.py`: Practical demonstrations of list, dictionary, set, and generator comprehensions, nested loops, and an automated student report card builder.
- `comprehensions.md`: 10-section study notes on Python comprehensions, memory trade-offs, pitfalls, and practice Q&As.

## How to Run
```bash
python list_operations.py
python string_methods.py
python comprehensions.py
```
