# Python Closures, LEGB Scope & `nonlocal` Keyword

Understanding **how Python resolves variable names** and **how closures retain enclosing state** is essential for mastering decorators, function factories, and avoiding subtle bugs in loops and callbacks.

---

## 1. Definition

- **LEGB Rule:** Python searches variable names strictly in four nested scopes:
  1. **L — Local:** Inside the current function.
  2. **E — Enclosing:** Inside outer enclosing functions (for nested functions).
  3. **G — Global:** At the module (top) level.
  4. **B — Built-in:** Python's pre-loaded names (`len`, `print`, `int`, `Exception`).
- **Closure:** A nested function object that remembers and accesses variables from its enclosing lexical scope **even after the outer function has finished executing**.
- **`nonlocal`:** Keyword allowing an inner function to rebind/mutate a variable belonging to an enclosing function's scope (not module global!).

---

## 2. Why Use Closures?

- **Lightweight State Without Classes:** Instead of writing a full class for a single method (`__call__`), closures capture configuration cleanly (`make_multiplier(3)`).
- **Foundation of Decorators:** Every `@decorator` wrapper is a closure capturing `func`.
- **Encapsulation / Data Hiding:** External code cannot touch `count` inside `make_counter()` directly — only via the returned function.

---

## 3. Scope Keywords Comparison: `global` vs `nonlocal`

| Keyword | Target Scope | Where Used | Effect |
|---|---|---|---|
| *(none)* | Reads L -> E -> G -> B; writes create **Local** variable | Any function | Reassigning `x = 5` creates new local `x` |
| `nonlocal x` | Nearest **Enclosing** function scope (skipping Global) | Inside nested functions | Rebinding `x += 1` updates outer function's `x` |
| `global x` | Module **Global** scope | Any function | Rebinding `x += 1` updates top-level module `x` |

---

## 4. Practical Examples

### Example 1: Stateful Counter via `nonlocal`
```python
def make_counter(start=0):
    count = start

    def step():
        nonlocal count
        count += 1
        return count

    return step

c = make_counter(10)
print(c(), c())  # 11 12
```

### Example 2: Fixing the Loop Late-Binding Trap
```python
# ❌ Late binding: all functions share final i = 2
bad = [lambda: i for i in range(3)]
print([f() for f in bad])  # [2, 2, 2]

# ✅ Early binding via default parameter i=i
good = [lambda i=i: i for i in range(3)]
print([f() for f in good])  # [0, 1, 2]
```

---

## 5. Expected Output (`closures_and_nonlocal.py`)

```text
======================================================================
  1. LEGB RULE: LOCAL -> ENCLOSING -> GLOBAL -> BUILT-IN
======================================================================
Inside inner_scope()     : Local
Built-in len('Python')   : 6
Inside outer_scope()     : Enclosing
At module level          : Global

======================================================================
  2. BASIC CLOSURE & __CLOSURE__ INSPECTION
======================================================================
times_3(7)  = 21
times_10(7) = 70
Captured factor in times_3.__closure__: 3
...
Late-binding trap results (all add 3!): [13, 13, 13, 13]
Fixed early-binding results (0,1,2,3): [10, 11, 12, 13]
```

---

## 6. Explanation of Key Mechanics

1. **Why `count += 1` Fails Without `nonlocal` (`UnboundLocalError`):**
   When Python compiles `step()` and sees `count = count + 1`, it marks `count` as **local** to `step()`. Reading local `count` before assigning it raises `UnboundLocalError: cannot access local variable 'count'`. Declaring `nonlocal count` tells Python `count` belongs to the enclosing scope.
2. **Cell Objects (`__closure__`):**
   Captured variables live in heap-allocated `cell` objects referenced by both the outer scope (while running) and the inner function's `__closure__` tuple.
3. **Late Binding in Loops:**
   Closures store a **reference to the variable**, not a snapshot of its value at creation time. In `for i in range(4):`, all lambdas look up `i` *when called* — after the loop ended (`i == 3`). Binding `i=i` as a default argument evaluates `i` immediately during each iteration.

---

## 7. Important Points & Best Practices

1. **Prefer `nonlocal` over `global`:** `nonlocal` limits state to a single factory instance rather than polluting module-wide globals.
2. **Use `i=i` default arguments** whenever creating lambdas or helper functions inside loops.
3. **If a closure needs 3+ methods or complex state, refactor into a class:** Closures shine for 1-method factories and decorators.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| `count += 1` in nested function without `nonlocal` | `UnboundLocalError` | Add `nonlocal count` |
| `nonlocal x` when `x` is only module-global | `SyntaxError: no binding for nonlocal 'x' found` | `nonlocal` only finds enclosing function scopes; use `global` for module vars |
| Creating lambdas inside `for` loop without `i=i` | All lambdas use final loop value | Pass `lambda x, i=i: ...` |
| Shadowing built-ins (`list = [1, 2]`) | Local/global `list` hides built-in `list()` | Avoid naming variables after built-ins |

---

## 9. Quick Revision Notes

- Search order: **L**ocal -> **E**nclosing -> **G**lobal -> **B**uilt-in.
- Closure = inner function + captured enclosing cell variables (`fn.__closure__`).
- `nonlocal` modifies enclosing function variable; `global` modifies module-level variable.
- Loop lambda capture fix: `lambda arg, i=i: ...`.

---

## 10. Practice Questions & Answers

### Q1: What are the three criteria for a Python closure?
**Answer:** (1) A nested function exists inside an outer function, (2) the inner function references at least one variable from the outer function, and (3) the outer function returns the inner function.

### Q2: Why does `count += 1` inside an inner function raise `UnboundLocalError` without `nonlocal`?
**Answer:** Any assignment (`=`, `+=`) inside a function forces Python to treat that variable as local unless declared `nonlocal` or `global`. Reading an unassigned local raises `UnboundLocalError`.

### Q3: Can `nonlocal` be used to modify a module-level global variable?
**Answer:** No! `nonlocal` only searches enclosing function scopes and raises `SyntaxError` if the variable exists only at module level.

### Q4: Why do `[lambda: i for i in range(3)]` functions all return `2`?
**Answer:** Because closures are **late-binding** — `i` is looked up when each lambda is called after the loop finishes (`i == 2`). Fix with `[lambda i=i: i for i in range(3)]`.

### Q5: Write a closure `make_power(exp)` that returns functions like `square` and `cube`.
```python
def make_power(exp: int):
    def power(base: float) -> float:
        return base ** exp
    return power

square = make_power(2)
cube = make_power(3)
print(square(5), cube(2))  # 25 8
```
