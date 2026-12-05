"""
Chapter 5 - Data Structures: Strings & String Methods in Python
===============================================================
Covers Python string immutability, slicing, built-in methods, formatting,
and text manipulation patterns:
1. Indexing, Slicing & Reversal (s[start:stop:step])
2. Immutability Proof (Strings cannot be mutated in-place)
3. Case & Whitespace Cleaning Methods (upper, lower, title, strip, lstrip, rstrip)
4. Searching, Counting & Prefix/Suffix Checks (find, count, startswith, endswith)
5. Splitting, Joining & Replacing (split, join, replace, removeprefix/suffix)
6. Character Validation Methods (isdigit, isalpha, isalnum, isspace)
7. Modern f-String Formatting (Alignment, Padding, Currency & Precision)
8. Practical Exercises: Palindrome Checker & Clean Slug Generator

Author: Alok Choudhary
Repository: python-learning-journey
"""


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Indexing, Slicing & String Reversal
# ----------------------------------------------------------------------
section("1. String Indexing, Slicing & Reversal")

lang = "Python Programming"
print(f"Original      : '{lang}'")
print(f"First char    : '{lang[0]}' | Last char: '{lang[-1]}'")
print(f"Slice [0:6]   : '{lang[0:6]}'")
print(f"Slice [7:]    : '{lang[7:]}'")
print(f"Every 2nd char: '{lang[::2]}'")
print(f"Reversed [::-1]: '{lang[::-1]}'")


# ----------------------------------------------------------------------
# 2. Immutability Demonstration
# ----------------------------------------------------------------------
section("2. String Immutability")

greeting = "Hello"
try:
    greeting[0] = "J"  # type: ignore[index]
except TypeError as err:
    print(f"Caught expected error when mutating str: {err}")

# Correct way: build a new string
updated_greeting = "J" + greeting[1:]
print(f"Original '{greeting}' -> New string '{updated_greeting}'")


# ----------------------------------------------------------------------
# 3. Case Conversion & Whitespace Cleaning
# ----------------------------------------------------------------------
section("3. Case Methods & Whitespace Trimming")

messy_input = "   alok choudhary  \n"
cleaned = messy_input.strip()
print(f"Raw     : {messy_input!r}")
print(f"strip() : {cleaned!r}")
print(f"upper() : {cleaned.upper()!r}")
print(f"title() : {cleaned.title()!r}")
print(f"swapcase: {'Python3'.swapcase()!r}")


# ----------------------------------------------------------------------
# 4. Searching, Counting & Validation
# ----------------------------------------------------------------------
section("4. Searching, Prefix/Suffix & Character Checks")

filename = "chapter_05_strings.py"
print(f"Filename              : {filename}")
print(f"startswith('chapter') : {filename.startswith('chapter')}")
print(f"endswith('.py')       : {filename.endswith('.py')}")
print(f"find('strings')       : {filename.find('strings')} (returns -1 if missing, unlike index())")
print(f"count('_')            : {filename.count('_')}")

samples = ["12345", "Alok", "Alok123", "   "]
print("\nCharacter Checks:")
for item in samples:
    print(f"  {item!r:<10} -> isdigit={item.isdigit()}, isalpha={item.isalpha()}, isalnum={item.isalnum()}")


# ----------------------------------------------------------------------
# 5. Splitting, Joining & Replacing
# ----------------------------------------------------------------------
section("5. split(), join(), replace() & removeprefix/suffix")

csv_row = "Alok,Python,Chapter-5,Strings"
parts = csv_row.split(",")
print(f"split(',') -> {parts}")

rejoined = " | ".join(parts)
print(f"' | '.join -> '{rejoined}'")

sentence = "Java is fast. Java is everywhere."
print(f"replace()  -> '{sentence.replace('Java', 'Python')}'")
print(f"removeprefix/suffix -> '{'v2_report.csv'.removeprefix('v2_').removesuffix('.csv')}'")


# ----------------------------------------------------------------------
# 6. Modern f-String Formatting (Alignment & Precision)
# ----------------------------------------------------------------------
section("6. f-String Formatting Specifiers")

items = [("Laptop", 1, 64999.5), ("Mouse", 2, 799.0), ("USB Hub", 3, 1250.25)]
print(f"{'Product':<12} {'Qty':>4} {'Unit Price':>12} {'Total':>12}")
print("-" * 44)
for product, qty, price in items:
    print(f"{product:<12} {qty:>4} Rs.{price:>9,.2f} Rs.{qty * price:>9,.2f}")


# ----------------------------------------------------------------------
# 7. Practical Utilities: Palindrome Checker & URL Slug Builder
# ----------------------------------------------------------------------
section("7. Practical String Algorithms")


def is_palindrome(text: str) -> bool:
    normalized = "".join(ch.lower() for ch in text if ch.isalnum())
    return normalized == normalized[::-1]


def make_url_slug(title: str) -> str:
    return "-".join(title.strip().lower().split())


for phrase in ["Racecar", "A man a plan a canal Panama", "Python"]:
    print(f"  '{phrase}' -> Palindrome? {is_palindrome(phrase)}")

blog_title = "   Learn Python Strings   In   Depth   "
print(f"\nBlog Title : {blog_title!r}")
print(f"URL Slug   : '{make_url_slug(blog_title)}'")

print("\nAll String Method demonstrations executed successfully!")
