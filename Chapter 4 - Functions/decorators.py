"""
Chapter 4 - Functions: Decorators in Python
==========================================
A comprehensive demonstration of Python decorators:
1. Functions as First-Class Citizens (Passing & Returning functions)
2. Basic Decorator Structure & The @ Syntax Sugar
3. Decorating Functions with Arguments (*args, **kwargs)
4. Preserving Metadata with @functools.wraps
5. Practical Example 1: Execution Time Profiler (@time_it)
6. Practical Example 2: Call Logging & Audit Trail (@log_execution)
7. Advanced: Decorators with Arguments (@repeat(times=3), @retry)
8. Stacking / Chaining Multiple Decorators & Execution Order
9. Real-World Simulation: Role-Based Access Control (RBAC @require_role)

Author: Alok Choudhary
Repository: python-learning-journey
"""

import functools
import time
from typing import Any, Callable


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. First-Class Functions: Foundation of Decorators
# ----------------------------------------------------------------------
section("1. Functions as First-Class Citizens")

def shout(text: str) -> str:
    """Returns text in uppercase with exclamation marks."""
    return text.upper() + "!!!"

def whisper(text: str) -> str:
    """Returns text in lowercase with ellipsis."""
    return text.lower() + "..."

def greet_person(formatter: Callable[[str], str], name: str) -> str:
    """Higher-order function that accepts another function as an argument."""
    return formatter(f"Hello, {name}")

print(greet_person(shout, "Alok"))
print(greet_person(whisper, "Alok"))


# ----------------------------------------------------------------------
# 2. Basic Decorator Structure & The @ Syntax Sugar
# ----------------------------------------------------------------------
section("2. Basic Decorator Mechanism")

def my_boundary_decorator(func: Callable[[], None]) -> Callable[[], None]:
    """A simple decorator that prints before and after messages."""
    def wrapper() -> None:
        print("[DECORATOR START] Preparing execution...")
        func()
        print("[DECORATOR END] Execution completed successfully.\n")
    return wrapper

# Method A: Manual decoration (how Python works under the hood)
def original_work() -> None:
    print("  -> Doing some core background work.")

decorated_work = my_boundary_decorator(original_work)
print("Calling manually decorated function:")
decorated_work()

# Method B: Using @ syntactic sugar
@my_boundary_decorator
def core_task() -> None:
    print("  -> Doing another critical task with @ syntax sugar.")

print("Calling @my_boundary_decorator decorated function:")
core_task()


# ----------------------------------------------------------------------
# 3. Decorating Functions with Arguments (*args, **kwargs)
# ----------------------------------------------------------------------
section("3. Decorating Functions with Arguments & Return Values")

def safe_math_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    """Wraps functions that accept arguments and return values."""
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"[MATH LOGGER] Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[MATH LOGGER] Returned result: {result}")
        return result
    return wrapper

@safe_math_decorator
def calculate_rectangle_area(length: float, width: float) -> float:
    return length * width

@safe_math_decorator
def compute_power(base: int, exp: int = 2) -> int:
    return base ** exp

area = calculate_rectangle_area(12.5, 4.0)
power = compute_power(5, exp=3)


# ----------------------------------------------------------------------
# 4. Preserving Function Metadata with @functools.wraps
# ----------------------------------------------------------------------
section("4. Preserving Metadata with @functools.wraps")

def decorator_without_wraps(func: Callable[..., Any]) -> Callable[..., Any]:
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """This is the wrapper docstring."""
        return func(*args, **kwargs)
    return wrapper

def decorator_with_wraps(func: Callable[..., Any]) -> Callable[..., Any]:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        """Wrapper docstring (will be overridden by original func docstring)."""
        return func(*args, **kwargs)
    return wrapper

@decorator_without_wraps
def square_bad(n: int) -> int:
    """Calculate square of number (without wraps)."""
    return n * n

@decorator_with_wraps
def square_good(n: int) -> int:
    """Calculate square of number (with wraps)."""
    return n * n

print(f"Without @wraps -> Name: '{square_bad.__name__}', Doc: '{square_bad.__doc__}'")
print(f"With @wraps    -> Name: '{square_good.__name__}', Doc: '{square_good.__doc__}'")


# ----------------------------------------------------------------------
# 5. Practical Real-World Decorator: Execution Timer
# ----------------------------------------------------------------------
section("5. Practical Timer Decorator (@time_it)")

def time_it(func: Callable[..., Any]) -> Callable[..., Any]:
    """Measures and logs function elapsed execution time."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        start_time = time.perf_counter()
        result = func(*args, **kwargs)
        end_time = time.perf_counter()
        elapsed_ms = (end_time - start_time) * 1000
        print(f"[TIMER] '{func.__name__}' executed in {elapsed_ms:.4f} ms")
        return result
    return wrapper

@time_it
def compute_sum_of_squares(limit: int) -> int:
    """Sum of squares using generator expression."""
    return sum(i * i for i in range(1, limit + 1))

total = compute_sum_of_squares(50_000)
print(f"Result for limit 50,000: {total}")


# ----------------------------------------------------------------------
# 6. Practical Real-World Decorator: Audit Logging
# ----------------------------------------------------------------------
section("6. Practical Audit Logging Decorator (@log_execution)")

def log_execution(func: Callable[..., Any]) -> Callable[..., Any]:
    """Logs entry, parameters, exit, and any unhandled exceptions."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        arg_repr = [repr(a) for a in args]
        kwarg_repr = [f"{k}={v!r}" for k, v in kwargs.items()]
        all_args = ", ".join(arg_repr + kwarg_repr)
        print(f"[AUDIT LOG] Entering: {func.__name__}({all_args})")
        try:
            val = func(*args, **kwargs)
            print(f"[AUDIT LOG] Exiting : {func.__name__} successfully -> {val!r}")
            return val
        except Exception as exc:
            print(f"[AUDIT LOG] FAILED  : {func.__name__} raised {type(exc).__name__}: {exc}")
            raise
    return wrapper

@log_execution
def register_user(username: str, role: str = "viewer") -> dict[str, str]:
    return {"user": username, "status": "active", "role": role}

user_data = register_user("alok_coder", role="developer")


# ----------------------------------------------------------------------
# 7. Advanced Decorator: Decorators with Arguments
# ----------------------------------------------------------------------
section("7. Advanced: Decorators with Arguments (@repeat)")

def repeat(times: int = 2) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator factory that accepts configuration parameters."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            last_result = None
            for iteration in range(1, times + 1):
                print(f"[REPEAT {iteration}/{times}] Running {func.__name__}...")
                last_result = func(*args, **kwargs)
            return last_result
        return wrapper
    return decorator

@repeat(times=3)
def send_ping(server_ip: str) -> str:
    print(f"  -> Ping response received from {server_ip}")
    return "PONG_OK"

status = send_ping("192.168.1.10")


# ----------------------------------------------------------------------
# 8. Stacking Multiple Decorators (Chaining)
# ----------------------------------------------------------------------
section("8. Chaining Multiple Decorators")

def bold(func: Callable[[], str]) -> Callable[[], str]:
    @functools.wraps(func)
    def wrapper() -> str:
        return f"<b>{func()}</b>"
    return wrapper

def italic(func: Callable[[], str]) -> Callable[[], str]:
    @functools.wraps(func)
    def wrapper() -> str:
        return f"<i>{func()}</i>"
    return wrapper

@bold
@italic
def get_status_badge() -> str:
    return "ONLINE"

# Stacking order:
# get_status_badge = bold(italic(get_status_badge))
print(f"Chained output: {get_status_badge()}")


# ----------------------------------------------------------------------
# 9. Real-World Scenario: Role-Based Authorization
# ----------------------------------------------------------------------
section("9. Real-World Role-Based Authorization Simulation")

CURRENT_USER: dict[str, str] = {"name": "Alok", "role": "admin"}

def require_role(allowed_role: str) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Decorator to enforce role permissions before function execution."""
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            user_role = CURRENT_USER.get("role", "guest")
            if user_role != allowed_role:
                raise PermissionError(
                    f"Access Denied: User '{CURRENT_USER.get('name')}' has role '{user_role}', "
                    f"but '{allowed_role}' is required for {func.__name__}."
                )
            print(f"[AUTH OK] User '{CURRENT_USER.get('name')}' verified as '{user_role}'.")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@require_role("admin")
def flush_database_cache() -> str:
    return "Cache cleared successfully."

@require_role("superadmin")
def delete_all_accounts() -> str:
    return "All accounts wiped."

# Authorized call
result_cache = flush_database_cache()
print(f"Result: {result_cache}")

# Unauthorized call handled gracefully
try:
    delete_all_accounts()
except PermissionError as err:
    print(f"Caught expected authorization error: {err}")

print("\nAll Decorator demonstrations executed successfully!")
