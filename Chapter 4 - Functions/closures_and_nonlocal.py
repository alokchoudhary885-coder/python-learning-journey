"""
Chapter 4 - Functions: Closures, LEGB Scope & 'nonlocal' Keyword
================================================================
Deep dive into lexical scoping and closures in Python:
1. LEGB Scope Resolution (Local -> Enclosing -> Global -> Built-in)
2. Anatomy of a Closure & __closure__ / cell_contents Inspection
3. Function Factories (Creating Customized Multipliers & Discount Rules)
4. Mutating Enclosing State with 'nonlocal' (Counter & Rate Limiter)
5. Classic Python Trap: Late Binding in Loops & Default Argument Fix
6. Practical Example: Stateful Memoized Fibonacci & Tax Calculator

Author: Alok Choudhary
Repository: python-learning-journey
"""

from typing import Callable


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. LEGB Scope Lookup Rule
# ----------------------------------------------------------------------
section("1. LEGB Rule: Local -> Enclosing -> Global -> Built-in")

scope_var = "Global"


def outer_scope() -> None:
    scope_var = "Enclosing"

    def inner_scope() -> None:
        scope_var = "Local"
        print(f"Inside inner_scope()     : {scope_var}")  # L
        print(f"Built-in len('Python')   : {len('Python')}")  # B

    inner_scope()
    print(f"Inside outer_scope()     : {scope_var}")  # E


outer_scope()
print(f"At module level          : {scope_var}")  # G


# ----------------------------------------------------------------------
# 2. Closures & Inspecting Captured Cells
# ----------------------------------------------------------------------
section("2. Basic Closure & __closure__ Inspection")


def make_multiplier(factor: int) -> Callable[[int], int]:
    """Outer factory remembers 'factor' even after make_multiplier exits."""

    def multiply(value: int) -> int:
        return value * factor

    return multiply


times_3 = make_multiplier(3)
times_10 = make_multiplier(10)

print(f"times_3(7)  = {times_3(7)}")
print(f"times_10(7) = {times_10(7)}")
print(f"Captured factor in times_3.__closure__: {times_3.__closure__[0].cell_contents}")


# ----------------------------------------------------------------------
# 3. Mutating Enclosing Variables with 'nonlocal'
# ----------------------------------------------------------------------
section("3. Stateful Closures with 'nonlocal'")


def make_counter(start: int = 0) -> Callable[[], int]:
    count = start

    def increment() -> int:
        nonlocal count  # Rebinds 'count' in enclosing scope instead of creating a new local!
        count += 1
        return count

    return increment


hits_counter = make_counter(100)
print(f"Call 1: {hits_counter()}")
print(f"Call 2: {hits_counter()}")
print(f"Call 3: {hits_counter()}")

# Independent closure instance maintains its own state
page_counter = make_counter(0)
print(f"Separate counter Call 1: {page_counter()}")


# ----------------------------------------------------------------------
# 4. Classic Trap: Late Binding in Loops
# ----------------------------------------------------------------------
section("4. Late Binding Trap in Loops & How to Fix It")

# BUGGY: All lambdas reference the SAME loop variable 'i', whose final value is 3
bad_funcs = [lambda x: x + i for i in range(4)]
print("Late-binding trap results (all add 3!):", [fn(10) for fn in bad_funcs])

# FIXED: Bind current 'i' eagerly using default parameter i=i
good_funcs = [lambda x, i=i: x + i for i in range(4)]
print("Fixed early-binding results (0,1,2,3):", [fn(10) for fn in good_funcs])


# ----------------------------------------------------------------------
# 5. Practical Real-World Closure: Configurable Tax & Discount Pipeline
# ----------------------------------------------------------------------
section("5. Practical Closure: Regional Tax Calculator")


def create_tax_calculator(region: str, gst_rate: float) -> Callable[[float], float]:
    def final_price(base_price: float) -> float:
        tax = base_price * (gst_rate / 100)
        total = round(base_price + tax, 2)
        print(f"  [{region} {gst_rate}% GST] Base Rs. {base_price:.2f} -> Total Rs. {total:.2f}")
        return total

    return final_price


india_electronics = create_tax_calculator("India-Electronics", 18.0)
india_books = create_tax_calculator("India-Books", 5.0)

india_electronics(1000.0)
india_books(500.0)

print("\nAll Closures & nonlocal demonstrations executed successfully!")
