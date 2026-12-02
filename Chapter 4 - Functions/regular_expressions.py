"""
Chapter 4 - Functions: Regular Expressions ('re' Module) in Python
=================================================================
A practical guide to pattern matching, text extraction, validation, and
search-and-replace using Python's built-in 're' module:
1. Raw Strings (r"...") & Core Functions: search, match, fullmatch
2. Finding All Matches: findall() & finditer() with Match Positions
3. Character Classes, Quantifiers & Anchors (\d, \w, \s, +, *, ?, ^, $)
4. Capturing Groups (...) & Named Groups (?P<name>...)
5. Search-and-Replace & Splitting: re.sub(), re.split()
6. Compiling Reusable Patterns: re.compile() & Flags (re.IGNORECASE)
7. Real-World Validation: Email, Phone Numbers & Log Parsing

Author: Alok Choudhary
Repository: python-learning-journey
"""

import re


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Core Matching Functions: match(), search(), fullmatch()
# ----------------------------------------------------------------------
section("1. match() vs search() vs fullmatch()")

text = "Python 3.14 was released for developers."

# match() checks ONLY at the beginning of the string
m_start = re.match(r"Python", text)
m_mid = re.match(r"released", text)
print(f"re.match('Python')   : {m_start.group() if m_start else None}")
print(f"re.match('released') : {m_mid}")

# search() scans the ENTIRE string for the FIRST occurrence
s_mid = re.search(r"released", text)
print(f"re.search('released'): '{s_mid.group()}' at span {s_mid.span()}" if s_mid else "None")

# fullmatch() requires the ENTIRE string to match the pattern
pin_valid = re.fullmatch(r"\d{4}", "4829")
pin_bad = re.fullmatch(r"\d{4}", "4829abc")
print(f"PIN '4829' valid?    : {bool(pin_valid)}")
print(f"PIN '4829abc' valid? : {bool(pin_bad)}")


# ----------------------------------------------------------------------
# 2. Extracting Multiple Matches: findall() & finditer()
# ----------------------------------------------------------------------
section("2. Extracting Matches with findall() & finditer()")

invoice = "Order #1045: Laptop Rs. 65000, Mouse Rs. 1200, Keyboard Rs. 2500"

# Extract all numbers (\d+ means one or more digits)
numbers = re.findall(r"\d+", invoice)
print(f"All numbers extracted: {numbers}")

# finditer() yields Match objects lazily with exact start/end indices
print("Prices with positions:")
for match in re.finditer(r"Rs\.\s(\d+)", invoice):
    print(f"  Amount '{match.group(1)}' found at index {match.span()}")


# ----------------------------------------------------------------------
# 3. Capturing Groups & Named Groups
# ----------------------------------------------------------------------
section("3. Capturing Groups & Named Groups")

log_line = "2026-12-02 23:15:40 [ERROR] User=alok_choudhary Status=500"
log_pattern = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"\[(?P<level>[A-Z]+)\]\s+"
    r"User=(?P<user>\w+)\s+Status=(?P<status>\d+)"
)

parsed = log_pattern.search(log_line)
if parsed:
    print("Parsed structured log record:")
    print(f"  groupdict(): {parsed.groupdict()}")


# ----------------------------------------------------------------------
# 4. Substitution & Splitting: re.sub() & re.split()
# ----------------------------------------------------------------------
section("4. Search-and-Replace (re.sub) & Splitting (re.split)")

# Mask sensitive card digits, keeping only last 4 digits
card_msg = "Payment charged to card 4111-2222-3333-9876 successfully."
masked_msg = re.sub(r"\d{4}-\d{4}-\d{4}-(\d{4})", r"XXXX-XXXX-XXXX-\1", card_msg)
print(f"Original: {card_msg}")
print(f"Masked  : {masked_msg}")

# Collapse multiple irregular spaces/punctuation when splitting
messy_csv = "Alok,  Python;   NumPy |  OOP  , Files"
tokens = re.split(r"[,;|]\s*", messy_csv)
print(f"Cleaned tokens: {[t.strip() for t in tokens]}")


# ----------------------------------------------------------------------
# 5. Regex Flags & Case-Insensitive Matching
# ----------------------------------------------------------------------
section("5. Using re.compile() & Flags (re.IGNORECASE)")

keywords_pattern = re.compile(r"\bpython\b", flags=re.IGNORECASE)
sample_sentences = [
    "Learning PYTHON is fun.",
    "pythonic code reads cleanly.",
    "Python developers love automation.",
]

for sentence in sample_sentences:
    hits = keywords_pattern.findall(sentence)
    print(f"  '{sentence}' -> word matches: {hits}")


# ----------------------------------------------------------------------
# 6. Practical Validators: Email & Indian Mobile Number
# ----------------------------------------------------------------------
section("6. Practical Validators: Email & Phone")

email_regex = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
phone_regex = re.compile(r"^(?:\+91[-\s]?)?[6-9]\d{9}$")

emails = ["alok.coder@example.com", "invalid-email@", "user@domain.co.in", "bad@.com"]
phones = ["+91 9876543210", "9123456789", "1234567890", "+91-7000012345"]

print("Email Validation:")
for em in emails:
    print(f"  {em:<24} -> {'VALID' if email_regex.fullmatch(em) else 'INVALID'}")

print("\nPhone Validation:")
for ph in phones:
    print(f"  {ph:<18} -> {'VALID' if phone_regex.fullmatch(ph) else 'INVALID'}")

print("\nAll Regular Expressions demonstrations executed successfully!")
