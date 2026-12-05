# Classic Loop Algorithms & Nested Patterns in Python

Mastering `for` and `while` loops requires practicing real logic patterns: number theory (`while` digit extraction), prime sieves, nested pattern loops, and $O(\log n)$ iterative search.

---

## 1. Definition

- **Loop Algorithms:** Structured iterative procedures using `for`, `while`, counters, accumulators, and early exit (`break`/`return`) to compute mathematical or searching results cleanly.
- **Nested Loops:** Placing an inner loop inside an outer loop (commonly used for 2D grids, matrices, multiplication tables, and visual star/number patterns).

---

## 2. Why Practice Classic Loop Patterns?

- **Builds Algorithmic Thinking:** Converts step-by-step mental logic into clean iteration bounds without off-by-one errors.
- **Interview & Exam Essentials:** Fibonacci, Prime checking, Armstrong numbers, Number Reversal, and Binary Search are among the most frequently asked foundational coding questions.
- **Efficiency Awareness:** Knowing why checking divisors up to $\sqrt{n}$ (`d * d <= n`) beats checking up to `n` turns an $O(n)$ check into $O(\sqrt{n})$.

---

## 3. Complexity & Pattern Summary

| Algorithm | Loop Type | Time Complexity | Key Trick |
|---|---|---|---|
| Iterative Fibonacci | `for` | $O(n)$ | Tuple swap `a, b = b, a + b` |
| Primality Check | `while` | $O(\sqrt{n})$ | Stop when `divisor * divisor > n` |
| Sieve of Eratosthenes | Nested `for` | $O(n \log \log n)$ | Mark multiples starting at `num * num` |
| Reverse Digits / Armstrong | `while n > 0` | $O(\log_{10} n)$ | Extract last digit with `% 10`, drop with `//= 10` |
| Binary Search | `while low <= high` | $O(\log n)$ | Halve search interval using `mid` |

---

## 4. Practical Examples

### Example 1: Reversing Digits with `while`
```python
n = 45892
rev = 0
while n > 0:
    rev = rev * 10 + (n % 10)
    n //= 10
print(rev)  # 29854
```

### Example 2: Iterative Binary Search
```python
def binary_search(nums, target):
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

---

## 5. Expected Output (`loop_patterns_and_algorithms.py`)

```text
======================================================================
  1. ITERATIVE FIBONACCI SEQUENCE
======================================================================
First 12 Fibonacci numbers: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89]

======================================================================
  2. PRIME CHECKING & SIEVE OF ERATOSTHENES
======================================================================
Is 29 prime? True | Is 49 prime? False
Primes up to 40 (Sieve): [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
...
```

---

## 6. Explanation of Key Mechanics

1. **Why Stop Primality Checks at $\sqrt{n}$?**
   If `n = a * b`, both `a` and `b` cannot exceed $\sqrt{n}$. So if no integer $\le \sqrt{n}$ divides `n`, `n` is guaranteed prime!
2. **Tuple Swapping in Fibonacci:**
   `a, b = b, a + b` evaluates the right-hand side `(b, a + b)` **before** assigning, eliminating the need for a temporary variable `temp`.
3. **Floor Division `//=` vs `/` in Digit Extraction:**
   In Python 3, `123 / 10` gives `12.3` (`float`), causing an infinite decimal loop! Always use integer floor division `n //= 10` when peeling digits.

---

## 7. Important Points & Best Practices

1. **Always double-check `range(start, stop)` boundaries:** `range(1, n + 1)` includes `n`; `range(1, n)` stops at `n - 1`.
2. **Keep Binary Search inputs sorted:** Binary search silently fails on unsorted lists.
3. **Prefer iterative loops over naive recursion for Fibonacci:** Iterative takes $O(n)$ time and $O(1)$ space; naive recursion takes $O(2^n)$ exponential time.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| Using `n /= 10` in digit loop | Produces floats (`0.123`) & infinite/wrong loop | Use integer division `n //= 10` |
| `range(2, n)` in prime check | Slow $O(n)$ loop & edge-case fail for `n < 2` | Guard `if n < 2: return False` and stop at `d * d <= n` |
| `while low < high` in binary search | Misses match when `low == high` | Use `while low <= high:` |
| Modifying loop variable manually in `for` | Changing `i` inside `for i in range(5):` is overwritten next step | Use a `while` loop if step varies |

---

## 9. Quick Revision Notes

- Fibonacci step: `a, b = b, a + b`
- Digit peel: `digit = n % 10; n //= 10`
- Prime limit: `divisor * divisor <= n`
- Binary search middle: `mid = (low + high) // 2`

---

## 10. Practice Questions & Answers

### Q1: Why does `for i in range(5): i += 2` not skip iterations in Python?
**Answer:** On every iteration, the `for` loop pulls the next value directly from the `range` iterator and rebinds `i`, ignoring local reassignments inside the body.

### Q2: Why must `n //= 10` be used instead of `n /= 10` when summing digits of an integer?
**Answer:** `/` produces floating-point division (`15 / 10 == 1.5`), whereas `//` performs integer floor division (`15 // 10 == 1`) required to reach `0` cleanly.

### Q3: What is an Armstrong number? Give 3 examples.
**Answer:** A number equal to the sum of its digits each raised to the power of the total number of digits — e.g. `153` ($1^3 + 5^3 + 3^3 = 153$), `370`, and `371`.

### Q4: How many comparisons at most does Binary Search take on a sorted list of 1,024 elements?
**Answer:** At most $\lceil \log_2(1024) \rceil + 1 = 11$ checks (since $2^{10} = 1024$).

### Q5: Write a 5-line loop to compute the factorial `n!` iteratively.
```python
def factorial(n: int) -> int:
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```
