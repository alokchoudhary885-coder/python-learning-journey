# Chapter 4 - Functions, Functional Tools & Python Modules

This chapter provides a comprehensive exploration of Python functions, functional programming tools (`map`, `filter`, `reduce`), variable scope, and Python modules and the import system.

## Topics Covered
- Function definition (`def`) and return statements
- **Types of Arguments:** Positional, Keyword, Default, `*args`, and `**kwargs`
- **Variable Scope:** Local vs Global variables, variable shadowing, and the `global` keyword
- **Closures & LEGB Scope:** Lexical closures, `__closure__` inspection, `nonlocal` state, and loop late-binding fixes (`closures_and_nonlocal.py`)
- **Function Aliasing:** Treating functions as first-class objects
- **Nested Functions:** Inner helper functions and scope encapsulation
- **Ternary Operator:** Conditional expressions (`x if condition else y`)
- **Anonymous Functions:** Single-line `lambda` expressions & why lambda is not used everywhere
- **Functional Tools:**
  - `map()`: Transforming collections with functions and lambdas
  - `filter()`: Extracting elements matching criteria
  - `reduce()`: Cumulative aggregation using `functools`
- **Recursion:** Base cases, recursive cases, and call stack unwinding
- **Iterators & Generators:**
  - Iterable vs Iterator protocol (`__iter__`, `__next__`, `StopIteration`)
  - Custom iterator classes (`Countdown`)
  - Generator functions, `yield` keyword, state suspension, and resume mechanics
  - Memory profiling comparison (`sys.getsizeof` on list vs generator)
  - Generator expressions vs list comprehensions
  - Infinite sequences (Fibonacci stream)
  - Streaming data processing pipelines (Unix-pipe style log processing)
  - Advanced coroutines with `send()` and `close()`
- **Decorators & Higher-Order Functions:**
  - First-class function principles (passing and returning functions)
  - The `@` syntactic sugar vs manual wrapper calls
  - Decorating functions with arbitrary arguments (`*args`, `**kwargs`)
  - Preserving function metadata with `@functools.wraps`
  - Practical timers, audit loggers, and configurable decorators (`@repeat(times=3)`)
  - Decorator chaining order and real-world Role-Based Access Control (RBAC)
- **Python Modules & Imports:**
  - Defining custom modules (`my_module.py`) and importing them (`main.py`)
  - Built-in vs standard library vs third-party modules (`math`, `random`)
  - Regular expressions (`re` module): `match`, `search`, `fullmatch`, `findall`, `finditer`, `sub`, named groups, and validation (`regular_expressions.py`)
  - Specialized containers (`collections` module): `Counter`, `defaultdict`, `namedtuple`, `deque`, `ChainMap` (`collections_module.py`)
  - Iterator algebra (`itertools` module): `count`, `cycle`, `islice`, `product`, `permutations`, `combinations`, `accumulate`, `chain`, `groupby` (`itertools_module.py`)
  - Module aliasing with `as` (`module_aliasing.py`)
  - The actual Python import hierarchy: `sys.modules`, `sys.meta_path`, `sys.path`, finders, loaders, and preventing module shadowing (`import_hierarchy_demo.py`)

## Files in this Chapter

### Runnable Practice & Demonstration Scripts
- `practice.py`: Basic function declarations, arithmetic operations, and keyword argument handling.
- `types_of_arguments.py`: Comprehensive guide to positional, keyword, default, `*args`, and `**kwargs`.
- `variable_scope.py`: Local vs global variables, namespace behavior, and `global` keyword.
- `function_aliasing.py`: Aliasing function references, memory identity, and deleting original references.
- `nested_functions.py`: Inner helper functions and returning functions.
- `ternary_operator.py`: Inline conditional expressions and compact functions.
- `lambda_functions.py`: Anonymous functions with lambda, ternary operators, and `filter()`.
- `map_function.py`: Comprehensive `map()` demonstrations, multiple iterables, and 5 solved exercises.
- `reduce_function.py`: `reduce()` accumulator mechanics, initializer usage, and map/filter/reduce comparison.
- `lambda_vs_def.py`: Side-by-side comparison of `def` vs `lambda`, PEP 8 guidelines, and debugging stack traces.
- `my_module.py`: Sample user-defined module with functions and `if __name__ == "__main__":` guard.
- `main.py`: Importing and using functions from `my_module.py`.
- `math_module_demo.py`: Standard library `math` module demonstration (constants, rounding, powers, GCD).
- `random_module_demo.py`: Standard library `random` module demo (randint, choice, sample, shuffle, seeds).
- `random_module_functions.py`: Comprehensive guide to random distributions, weighted choices, and practical generators.
- `import_hierarchy_demo.py`: Step-by-step inspection of `sys.modules`, `sys.meta_path`, `sys.path`, and `__file__`.
- `module_aliasing.py`: Aliasing modules and functions with `as`, industry conventions, and best practices.
- `special_variables.py`: Exploration of `__name__`, `__file__`, `__doc__`, `__all__`, and `__dict__`.
- `datetime_module_demo.py`: Standard library `datetime` module demo (now, strftime, strptime, timestamps).
- `datetime_classes_demo.py`: Deep dive into `date`, `time`, `datetime`, `timedelta`, and `timezone` classes.
- `calendar_module_demo.py`: Standard library `calendar` module demo (month grids, isleap, weekday, monthrange).
- `arithmetic_module.py`: Pure business calculation logic module.
- `formatting_module.py`: Text, header, and currency formatting utility module.
- `multiple_modules_demo.py`: Orchestrating calculations and formatting across multiple modules.
- `recursion.py`: Clean recursive factorial implementation with formula expansion.
- `generators_and_iterators.py`: Complete guide to iteration protocol, custom iterators, generators, `yield`, memory profiling, infinite streams, and pipelines.
- `decorators.py`: Comprehensive decorator masterclass covering closures, `@functools.wraps`, timer, logger, parameterized decorators, and RBAC auth.
- `regular_expressions.py`: Practical guide to Python's `re` module (`search`, `match`, `fullmatch`, `findall`, named groups, `sub`, `split`, email/phone validation).
- `collections_module.py`: Guide to `Counter`, `defaultdict`, `namedtuple`, `deque`, and `ChainMap` with a log analyzer example.
- `itertools_module.py`: Guide to infinite iterators, combinatorics (`product`, `permutations`, `combinations`), `accumulate`, `chain`, `compress`, and `groupby`.
- `closures_and_nonlocal.py`: Deep dive into LEGB scope resolution, closures, `nonlocal` stateful factories, and late-binding loop fixes.
- `assignment.py`: Nine progressive practical assignments covering all concepts with solutions.

### Topic-Specific Study & Revision Notes
- `notes.md`: Chapter-wide synthesis notes and index.
- `closures_and_nonlocal.md`: 10-section guide to LEGB scope, `nonlocal` vs `global`, late-binding pitfalls, and practice Q&As.
- `itertools_module.md`: 10-section guide to `itertools` lazy pipelines, sorting before `groupby`, pitfalls, and practice Q&As.
- `collections_module.md`: 10-section guide to `collections` containers, $O(1)$ `deque` advantages, pitfalls, and practice Q&As.
- `regular_expressions.md`: 10-section complete guide on regex metacharacters, raw strings, greedy vs lazy quantifiers, and practice Q&As.
- `generators_and_iterators.md`: 10-section masterclass on Python iterators, generators, lazy evaluation, memory efficiency, and 5 practice Q&As.
- `decorators.md`: 10-section masterclass guide on Python decorators, `@functools.wraps`, syntax sugar, and 5 practice Q&As.
- `map_function.md`: 10-section guide on `map()` with Q&A.
- `reduce_function.md`: 10-section guide on `reduce()` with Q&A.
- `why_not_lambda_everywhere.md`: 10-section analysis of `lambda` vs `def`.
- `modules_in_python.md`: 10-section guide on predefined and custom modules.
- `random_module.md`: 10-section guide on random functions, weighted selections, and reproducibility.
- `multiple_modules.md`: 10-section guide on coordinating multiple modules and avoiding circular imports.
- `special_variables.md`: 10-section guide on Python special (dunder) variables.
- `datetime_module.md`: 10-section guide on datetime formatting (strftime/strptime) and timestamps.
- `datetime_classes.md`: 10-section guide on date, time, datetime, timedelta, and timezone classes.
- `calendar_module.md`: 10-section guide on calendar generation, leap years, and weekday indexing.
- `python_import_hierarchy.md`: 10-section guide on import mechanics and shadowing risks.
- `module_aliasing.md`: 10-section guide on `import ... as ...` conventions.

## How to Run
Run any script directly from this folder:
```bash
python map_function.py
python reduce_function.py
python lambda_vs_def.py
python main.py
python math_module_demo.py
python random_module_demo.py
python import_hierarchy_demo.py
python module_aliasing.py
python assignment.py
```
