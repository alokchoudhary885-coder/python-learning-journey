"""
Chapter 3 - Control Flow: Classic Loop Algorithms & Nested Patterns
=================================================================
Strengthens loop mastery with classic interview & logic-building problems:
1. Fibonacci Series Generation (Iterative O(n) Time, O(1) Space)
2. Primality Test & Sieve of Eratosthenes (Finding Primes up to N)
3. Digit Manipulation: Reverse a Number, Digit Sum & Armstrong Number
4. Nested Loops: Right Triangle, Inverted Triangle & Centered Pyramid
5. Control Flow Search: Iterative Binary Search & Loop-Else Pattern

Author: Alok Choudhary
Repository: python-learning-journey
"""


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Iterative Fibonacci Sequence
# ----------------------------------------------------------------------
section("1. Iterative Fibonacci Sequence")

def generate_fibonacci(count: int) -> list[int]:
    a, b = 0, 1
    result: list[int] = []
    for _ in range(count):
        result.append(a)
        a, b = b, a + b
    return result

print(f"First 12 Fibonacci numbers: {generate_fibonacci(12)}")


# ----------------------------------------------------------------------
# 2. Prime Numbers & Sieve of Eratosthenes
# ----------------------------------------------------------------------
section("2. Prime Checking & Sieve of Eratosthenes")

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True

def sieve_primes(limit: int) -> list[int]:
    if limit < 2:
        return []
    is_p = [True] * (limit + 1)
    is_p[0] = is_p[1] = False
    for num in range(2, int(limit ** 0.5) + 1):
        if is_p[num]:
            for multiple in range(num * num, limit + 1, num):
                is_p[multiple] = False
    return [i for i, flag in enumerate(is_p) if flag]

print(f"Is 29 prime? {is_prime(29)} | Is 49 prime? {is_prime(49)}")
print(f"Primes up to 40 (Sieve): {sieve_primes(40)}")


# ----------------------------------------------------------------------
# 3. Digit Algorithms: Reverse, Sum & Armstrong Number
# ----------------------------------------------------------------------
section("3. Digit Manipulation (while Loop)")

def reverse_number(n: int) -> int:
    rev = 0
    temp = abs(n)
    while temp > 0:
        rev = rev * 10 + (temp % 10)
        temp //= 10
    return -rev if n < 0 else rev

def is_armstrong(n: int) -> bool:
    digits = str(n)
    power = len(digits)
    total = 0
    temp = n
    while temp > 0:
        total += (temp % 10) ** power
        temp //= 10
    return total == n

print(f"Reverse of 45892 : {reverse_number(45892)}")
armstrong_nums = [num for num in range(1, 500) if is_armstrong(num)]
print(f"Armstrong numbers (1-500): {armstrong_nums}")


# ----------------------------------------------------------------------
# 4. Nested Loops: Classic Triangle & Pyramid Patterns
# ----------------------------------------------------------------------
section("4. Nested Loop Patterns")

rows = 4
print("Right Triangle:")
for i in range(1, rows + 1):
    print("  " + "* " * i)

print("\nCentered Number Pyramid:")
for i in range(1, rows + 1):
    spaces = " " * (rows - i)
    nums = " ".join(str(x) for x in range(1, i + 1))
    print("  " + spaces + nums)


# ----------------------------------------------------------------------
# 5. Iterative Binary Search (while + break/else pattern)
# ----------------------------------------------------------------------
section("5. Iterative Binary Search")

def binary_search(sorted_nums: list[int], target: int) -> int:
    low, high = 0, len(sorted_nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_nums[mid] == target:
            return mid
        elif sorted_nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1

dataset = [4, 11, 18, 25, 33, 47, 59, 72]
for val in [33, 20]:
    idx = binary_search(dataset, val)
    status = f"found at index {idx}" if idx != -1 else "not present"
    print(f"Search {val:>2} in {dataset} -> {status}")

print("\nAll Loop Patterns & Algorithms executed successfully!")
