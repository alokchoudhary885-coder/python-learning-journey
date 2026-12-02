# Python Regular Expressions (`re` Module): Complete Guide

A **Regular Expression (Regex)** is a compact sequence of characters that defines a search pattern. Python's built-in `re` module lets you validate inputs, extract structured data from logs, mask sensitive strings, and clean messy text quickly.

---

## 1. Definition

- **Regex Pattern:** A rule string (written as a Python raw string `r"..."`) describing text structure using literals, character classes (`\d`, `\w`), quantifiers (`+`, `*`, `{n}`), and anchors (`^`, `$`).
- **`re` Module:** Python's standard library engine for compiling and executing regular expressions.

---

## 2. Why Use Raw Strings (`r"..."`) and Regex?

- **No Backslash Escaping Chaos:** Python interprets `\n` or `\b` inside normal strings before `re` sees them. Using `r"\bword\b"` ensures backslashes reach the regex engine intact.
- **Powerful Parsing in 1 Line:** Tasks like validating emails, extracting prices from invoices, or masking credit card digits take dozens of `if/split` lines manually, or a single readable regex.

---

## 3. Core `re` Functions & Metacharacters

### Key Functions
| Function | Behavior |
|---|---|
| `re.match(pat, s)` | Matches pattern **only at index 0** (start of string) |
| `re.search(pat, s)` | Scans entire string and returns the **first** `Match` object |
| `re.fullmatch(pat, s)` | Matches only if the **entire string** conforms to the pattern |
| `re.findall(pat, s)` | Returns a `list` of all matched substrings/groups |
| `re.finditer(pat, s)` | Returns an iterator of `Match` objects (memory efficient + indices) |
| `re.sub(pat, repl, s)` | Replaces matches with `repl` |
| `re.split(pat, s)` | Splits string wherever pattern matches |
| `re.compile(pat)` | Pre-compiles a regex for reuse in loops |

### Common Metacharacters
| Token | Meaning | Token | Meaning |
|---|---|---|---|
| `\d` / `\D` | Digit (`0–9`) / Non-digit | `+` | 1 or more repetitions |
| `\w` / `\W` | Word char (`a-zA-Z0-9_`) / Non-word | `*` | 0 or more repetitions |
| `\s` / `\S` | Whitespace / Non-whitespace | `?` | 0 or 1 (optional / non-greedy) |
| `.` | Any character except `\n` | `{m,n}` | Between `m` and `n` repetitions |
| `^` / `$` | Start / End of string | `\b` | Word boundary |

---

## 4. Practical Examples

### Example 1: Named Groups on Log Lines
```python
import re

line = "2026-12-02 23:15:40 [ERROR] User=alok_choudhary Status=500"
pattern = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2})\s+(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"\[(?P<level>[A-Z]+)\]\s+User=(?P<user>\w+)\s+Status=(?P<status>\d+)"
)
match = pattern.search(line)
print(match.groupdict())
```

### Example 2: Masking Sensitive Numbers with `re.sub`
```python
msg = "Card: 4111-2222-3333-9876"
masked = re.sub(r"\d{4}-\d{4}-\d{4}-(\d{4})", r"XXXX-XXXX-XXXX-\1", msg)
print(masked)  # Card: XXXX-XXXX-XXXX-9876
```

---

## 5. Expected Output (`regular_expressions.py`)

```text
======================================================================
  1. MATCH() VS SEARCH() VS FULLMATCH()
======================================================================
re.match('Python')   : Python
re.match('released') : None
re.search('released'): 'released' at span (16, 24)
PIN '4829' valid?    : True
PIN '4829abc' valid? : False
...
======================================================================
  6. PRACTICAL VALIDATORS: EMAIL & PHONE
======================================================================
Email Validation:
  alok.coder@example.com   -> VALID
  invalid-email@           -> INVALID
  user@domain.co.in        -> VALID
  bad@.com                 -> INVALID
...
```

---

## 6. Explanation of Mechanics

1. **Greedy vs Non-Greedy Matching:** `*` and `+` are **greedy** (match as much text as possible). Adding `?` (`*?`, `+?`) makes them **lazy/non-greedy** (match the shortest valid substring).
2. **`re.match` Trap:** Beginners expect `re.match(r"dog", "the dog")` to match — it returns `None` because `"dog"` is not at index 0. Use `re.search()` for anywhere in the string, and `re.fullmatch()` for strict validation.
3. **`(?P<name>...)` Named Groups:** Make extraction self-documenting via `.groupdict()` instead of brittle positional numbers like `.group(3)`.

---

## 7. Important Points & Best Practices

1. **Always prefix patterns with `r"..."`** (raw string literals).
2. **Use `re.fullmatch()` (or `^...$`) for input validation** so trailing garbage characters don't pass.
3. **Pre-compile patterns with `re.compile()`** when running regex inside loops or parsing large datasets.
4. **Don't overuse regex for simple string ops:** If `"@gmail.com" in email` or `text.split(",")` solves it cleanly, simple `str` methods are faster and easier to read.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| Using `"\d+"` without `r` | Python escapes `\b`, `\n`, `\t` prematurely | Always write `r"\d+"` |
| `re.match(r"foo", "bar foo")` | Fails because `"foo"` isn't at start | Use `re.search()` |
| Forgetting `$` / `fullmatch` in validator | `"1234abc"` passes `re.match(r"\d{4}", ...)` | Use `re.fullmatch(r"\d{4}", s)` |
| Greedy `<.*>` on `"<a><b>"` | Matches entire `"<a><b>"` instead of `"<a>"` | Use non-greedy `r"<.*?>"` |

---

## 9. Quick Revision Cheat Sheet

```python
import re

re.search(r"\d+", "ID: 42")         # First match anywhere
re.fullmatch(r"[A-Z]{3}", "ABC")    # Whole string validation
re.findall(r"\b\w{4}\b", text)      # All 4-letter words
re.sub(r"\s+", " ", messy_text)     # Normalize whitespace
```

---

## 10. Practice Questions & Answers

### Q1: What is the difference between `re.match()` and `re.search()`?
**Answer:** `re.match()` checks only at the start (`index 0`) of the string, whereas `re.search()` scans the entire string to find the first match anywhere.

### Q2: Why should we write `r"\bhello\b"` instead of `"\bhello\b"`?
**Answer:** In normal Python strings, `\b` is the ASCII backspace character (`0x08`). Using a raw string `r"..."` passes literal `\b` (word boundary) to the regex engine.

### Q3: How do you convert greedy `.*` into non-greedy matching?
**Answer:** Append `?` after the quantifier: `.*?` or `.+?`.

### Q4: Which `re` function returns all matches along with their start and end indices lazily?
**Answer:** `re.finditer(pattern, text)` yields `Match` objects supporting `.group()`, `.start()`, `.end()`, and `.span()`.

### Q5: Write a regex to extract all hashtags (like `#Python`, `#Coding100`) from a social media post.
```python
import re
post = "Learning #Python and #DataScience in #2026!"
tags = re.findall(r"#\w+", post)
print(tags)  # ['#Python', '#DataScience', '#2026']
```
