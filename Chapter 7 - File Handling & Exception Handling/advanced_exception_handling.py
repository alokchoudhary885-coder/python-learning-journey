"""
Chapter 7 - File Handling & Exception Handling: Advanced Exception Handling
=========================================================================
Covers advanced error handling & defensive programming patterns in Python:
1. Built-in Common Exceptions Showcase (ValueError, TypeError, KeyError, AttributeError)
2. Exception Chaining: 'raise NewError(...) from original_err' & '__cause__'
3. Suppressing Exception Context: 'raise ... from None'
4. Re-raising Caught Exceptions after Logging ('raise')
5. Assertions ('assert' statement) for Internal Invariant Checks
6. Custom Context Managers (__enter__, __exit__) for Guaranteed Cleanup
7. @contextlib.contextmanager Decorator Pattern
8. Inspecting Stack Traces Safely with 'traceback' Module
9. Real-World Mini Practice: Safe Config & ATM Transaction Processor

Author: Alok Choudhary
Repository: python-learning-journey
"""

from contextlib import contextmanager
import traceback
from typing import Any, Generator


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Built-in Exception Types Showcase
# ----------------------------------------------------------------------
section("1. Common Built-in Exception Types")

scenarios: list[tuple[str, Any]] = [
    ("ValueError", lambda: int("not_a_number")),
    ("TypeError", lambda: "Age: " + 21),  # type: ignore[operator]
    ("KeyError", lambda: {"name": "Alok"}["grade"]),
    ("IndexError", lambda: [10, 20, 30][5]),
    ("AttributeError", lambda: (123).append(4)),  # type: ignore[attr-defined]
    ("ZeroDivisionError", lambda: 50 / 0),
]

for expected_name, action in scenarios:
    try:
        action()
    except Exception as err:
        print(f"  [{expected_name:<17}] Caught {type(err).__name__}: {err}")


# ----------------------------------------------------------------------
# 2. Exception Chaining ('raise ... from ...')
# ----------------------------------------------------------------------
section("2. Explicit Exception Chaining (raise ... from ...)")


class ConfigurationError(Exception):
    """Domain-level error raised when application config fails to load."""


def load_port_from_env(raw_port: str) -> int:
    try:
        port = int(raw_port)
        if not (1 <= port <= 65535):
            raise ValueError(f"Port {port} out of valid range 1-65535")
        return port
    except ValueError as original_err:
        # Preserve original technical exception as __cause__
        raise ConfigurationError(f"Invalid server PORT setting: '{raw_port}'") from original_err


try:
    load_port_from_env("abc")
except ConfigurationError as cfg_err:
    print(f"Domain Error : {cfg_err}")
    print(f"Root Cause   : {type(cfg_err.__cause__).__name__} -> {cfg_err.__cause__}")


# ----------------------------------------------------------------------
# 3. Suppressing Internal Traceback Context ('raise ... from None')
# ----------------------------------------------------------------------
section("3. Hiding Internal Details (raise ... from None)")


class UserLookupError(Exception):
    """Clean public error that hides internal storage details."""


def get_username(user_id: int) -> str:
    users_db = {101: "Alok", 102: "Priya"}
    try:
        return users_db[user_id]
    except KeyError:
        # Clean error for callers without confusing KeyError trace
        raise UserLookupError(f"User ID {user_id} not found.") from None


try:
    print(f"Found: {get_username(101)}")
    print(get_username(999))
except UserLookupError as err:
    print(f"Caught clean error: {err} (suppressed context? {err.__suppress_context__})")


# ----------------------------------------------------------------------
# 4. Re-raising Exceptions After Logging
# ----------------------------------------------------------------------
section("4. Log & Re-raise Pattern")


def process_payment(amount: float) -> None:
    try:
        if amount <= 0:
            raise ValueError("Payment amount must be greater than zero.")
        print(f"Payment of Rs. {amount:.2f} processed.")
    except ValueError as err:
        print(f"  [INTERNAL LOG] Payment failed cleanly logged: {err}")
        raise  # Re-raises the exact same active exception


try:
    process_payment(-250)
except ValueError as caller_err:
    print(f"  [CALLER HANDLER] Handled re-raised error: {caller_err}")


# ----------------------------------------------------------------------
# 5. Assertions ('assert') for Developer Invariants
# ----------------------------------------------------------------------
section("5. Assertions for Internal Sanity Checks")


def calculate_average(marks: list[float]) -> float:
    # Assertions verify programmer assumptions, NOT external user input
    assert len(marks) > 0, "marks list must not be empty!"
    return sum(marks) / len(marks)


print(f"Average marks: {calculate_average([85.0, 90.0, 95.0]):.2f}")

try:
    calculate_average([])
except AssertionError as assert_err:
    print(f"Caught AssertionError: {assert_err}")


# ----------------------------------------------------------------------
# 6. Class-Based Custom Context Manager (__enter__ & __exit__)
# ----------------------------------------------------------------------
section("6. Custom Context Manager (__enter__ / __exit__)")


class ManagedTaskTimer:
    """Custom context manager that guarantees cleanup even when an error occurs."""

    def __init__(self, task_name: str) -> None:
        self.task_name = task_name

    def __enter__(self) -> "ManagedTaskTimer":
        print(f"  [ENTER] Starting '{self.task_name}' and acquiring resources...")
        return self

    def __exit__(self, exc_type: Any, exc_val: Any, exc_tb: Any) -> bool:
        if exc_type is not None:
            print(f"  [EXIT - ERROR] '{self.task_name}' hit {exc_type.__name__}: {exc_val}")
        else:
            print(f"  [EXIT - OK] '{self.task_name}' finished cleanly.")
        print("  [CLEANUP] Releasing resources safely.")
        # Returning False lets any exception propagate normally; True suppresses it.
        return False


with ManagedTaskTimer("Report Generation"):
    print("    -> Writing report summary...")

try:
    with ManagedTaskTimer("Risky Sync"):
        print("    -> Connecting to remote endpoint...")
        raise ConnectionError("Server timed out")
except ConnectionError as conn_err:
    print(f"  Caller verified exception propagated after cleanup: {conn_err}")


# ----------------------------------------------------------------------
# 7. Generator-Based Context Manager (@contextmanager)
# ----------------------------------------------------------------------
section("7. @contextmanager Decorator Pattern")


@contextmanager
def safe_step(step_name: str) -> Generator[None, None, None]:
    print(f"  [SETUP] Initializing step: {step_name}")
    try:
        yield
    except Exception as err:
        print(f"  [ROLLBACK] Rolling back '{step_name}' due to {type(err).__name__}: {err}")
        raise
    finally:
        print(f"  [TEARDOWN] Finished step: {step_name}")


with safe_step("Update Profile"):
    print("    -> Profile saved successfully.")


# ----------------------------------------------------------------------
# 8. Inspecting Tracebacks Safely
# ----------------------------------------------------------------------
section("8. Formatting Tracebacks with traceback Module")


def deep_call() -> None:
    _ = 10 / 0


def outer_call() -> None:
    deep_call()


try:
    outer_call()
except ZeroDivisionError:
    tb_lines = traceback.format_exc().strip().splitlines()
    print("Captured formatted traceback (last 3 lines):")
    for line in tb_lines[-3:]:
        print(f"  {line}")


# ----------------------------------------------------------------------
# 9. Practice Challenge Solution: Safe ATM Transaction
# ----------------------------------------------------------------------
section("9. Practical Example: Safe ATM Transaction Processor")


class InvalidPINError(Exception):
    pass


class DailyLimitExceededError(Exception):
    pass


def atm_withdraw(pin: str, amount: float, balance: float, daily_limit: float = 20000.0) -> float:
    if pin != "4321":
        raise InvalidPINError("Entered PIN is incorrect!")
    if amount <= 0:
        raise ValueError("Withdrawal amount must be positive!")
    if amount > daily_limit:
        raise DailyLimitExceededError(f"Requested Rs. {amount} exceeds daily limit Rs. {daily_limit}.")
    if amount > balance:
        raise RuntimeError("Insufficient account balance!")
    return balance - amount


test_cases = [
    ("0000", 1000.0),
    ("4321", -500.0),
    ("4321", 25000.0),
    ("4321", 15000.0),
    ("4321", 3000.0),
]

current_balance = 10000.0
for pin_input, req_amount in test_cases:
    try:
        new_balance = atm_withdraw(pin_input, req_amount, current_balance)
    except (InvalidPINError, ValueError, DailyLimitExceededError, RuntimeError) as err:
        print(f"  [DECLINED] PIN={pin_input}, Amt={req_amount} -> {type(err).__name__}: {err}")
    else:
        current_balance = new_balance
        print(f"  [APPROVED] Withdrew Rs. {req_amount:.2f} | New Balance: Rs. {current_balance:.2f}")

print("\nAll Advanced Exception Handling examples passed!")
