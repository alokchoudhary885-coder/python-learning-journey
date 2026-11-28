"""
Chapter 5 - Data Structures: Comprehensions in Python
=====================================================
A comprehensive demonstration of all Python comprehension types:
1. List Comprehension - Basic Transformation
2. List Comprehension - Filtering with Conditions
3. List Comprehension - Multiple Iterables (Nested Loops)
4. Dictionary Comprehension - Creating and Inverting Mappings
5. Dictionary Comprehension - Filtering Key-Value Pairs
6. Set Comprehension - Unique Value Extraction
7. Generator Expression - Memory-Efficient Computation
8. Conditional (Ternary) Expressions inside Comprehensions
9. Practical Real-World Scenario: Student Report Card Builder

Author: Alok Choudhary
Repository: python-learning-journey
"""

import sys


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Basic List Comprehension: Transformation
# ----------------------------------------------------------------------
section("1. Basic List Comprehension: Transformation")

# Traditional approach (verbose)
squares_traditional = []
for n in range(1, 11):
    squares_traditional.append(n ** 2)

# Comprehension approach (Pythonic, concise, readable)
squares_comprehension = [n ** 2 for n in range(1, 11)]

print(f"Traditional approach : {squares_traditional}")
print(f"Comprehension approach: {squares_comprehension}")
print(f"Results match: {squares_traditional == squares_comprehension}")

# Celsius to Fahrenheit conversion
celsius_temps = [0, 10, 20, 30, 40, 100]
fahrenheit_temps = [(temp * 9 / 5) + 32 for temp in celsius_temps]
print(f"\nCelsius to Fahrenheit conversion:")
for c, f in zip(celsius_temps, fahrenheit_temps):
    print(f"  {c:>3}°C = {f:.1f}°F")


# ----------------------------------------------------------------------
# 2. List Comprehension with Filtering
# ----------------------------------------------------------------------
section("2. List Comprehension with Filter Conditions")

numbers = list(range(1, 21))

# Filter even numbers
evens = [n for n in numbers if n % 2 == 0]
print(f"All numbers  : {numbers}")
print(f"Even numbers : {evens}")

# Filter prime numbers using a helper function
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

primes = [n for n in numbers if is_prime(n)]
print(f"Prime numbers: {primes}")

# Extract only long names (more than 5 characters)
names = ["Alok", "Ravi", "Siddharth", "John", "Priya", "Abhishek", "Sam"]
long_names = [name for name in names if len(name) > 5]
print(f"\nAll names : {names}")
print(f"Long names: {long_names}")


# ----------------------------------------------------------------------
# 3. Nested List Comprehension (Multiple Iterables)
# ----------------------------------------------------------------------
section("3. Nested List Comprehension - Cartesian Products")

# 3x3 Multiplication Table using nested comprehension
multiplications = [(a, b, a * b) for a in range(1, 4) for b in range(1, 4)]
print("Mini Multiplication Table (3x3):")
for row in multiplications:
    print(f"  {row[0]} x {row[1]} = {row[2]}")

# Flattening a 2D matrix using nested comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(f"\nOriginal 2D matrix: {matrix}")
print(f"Flattened list    : {flat}")

# Generating coordinate pairs that are NOT on the diagonal
coordinates = [(x, y) for x in range(4) for y in range(4) if x != y]
print(f"\nOff-diagonal coordinates (4x4): {coordinates}")


# ----------------------------------------------------------------------
# 4. Dictionary Comprehension: Create & Invert Mappings
# ----------------------------------------------------------------------
section("4. Dictionary Comprehension")

# Creating a word-length mapping
words = ["python", "java", "javascript", "rust", "c", "kotlin"]
word_length_map = {word: len(word) for word in words}
print(f"Word → Length mapping:")
for word, length in word_length_map.items():
    print(f"  '{word}': {length} characters")

# Inverting a dictionary (swap keys and values)
original = {"red": "#FF0000", "green": "#00FF00", "blue": "#0000FF"}
inverted = {hex_code: color for color, hex_code in original.items()}
print(f"\nOriginal  : {original}")
print(f"Inverted  : {inverted}")

# Squaring dictionary from a list of numbers
numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squared_dict = {n: n ** 2 for n in numbers_list}
print(f"\nNumber → Square dictionary: {squared_dict}")


# ----------------------------------------------------------------------
# 5. Dictionary Comprehension with Filtering
# ----------------------------------------------------------------------
section("5. Dictionary Comprehension with Filtering")

student_scores = {
    "Alok": 92, "Priya": 78, "Ravi": 55, "Siddharth": 85,
    "John": 45, "Nisha": 95, "Sam": 65
}

# Keep only students who passed (score >= 60)
passed_students = {name: score for name, score in student_scores.items() if score >= 60}
failed_students = {name: score for name, score in student_scores.items() if score < 60}

print(f"All Students  : {student_scores}")
print(f"Passed (≥60)  : {passed_students}")
print(f"Failed (<60)  : {failed_students}")

# Score range: Create a grade letter map
grade_map = {
    name: "A" if score >= 90 else "B" if score >= 75 else "C" if score >= 60 else "F"
    for name, score in student_scores.items()
}
print(f"\nGrade Map     : {grade_map}")


# ----------------------------------------------------------------------
# 6. Set Comprehension
# ----------------------------------------------------------------------
section("6. Set Comprehension - Unique Value Extraction")

# Extract unique word lengths from a sentence
sentence = "the quick brown fox jumps over the lazy dog"
unique_lengths = {len(word) for word in sentence.split()}
print(f"Sentence: '{sentence}'")
print(f"Unique word lengths: {sorted(unique_lengths)}")

# Extract unique first characters from names
names_list = ["Alok", "Amit", "Ravi", "Rohit", "Priya", "Priti", "Sam"]
unique_initials = {name[0].upper() for name in names_list}
print(f"\nNames     : {names_list}")
print(f"Unique initials (via set comprehension): {sorted(unique_initials)}")

# Remove duplicates while applying a transformation
raw_scores = [85, 92, 85, 78, 92, 55, 78, 100, 55]
unique_scores = {score for score in raw_scores}
print(f"\nRaw scores (with duplicates): {raw_scores}")
print(f"Unique scores (via set comp): {sorted(unique_scores)}")


# ----------------------------------------------------------------------
# 7. Generator Expression vs List Comprehension
# ----------------------------------------------------------------------
section("7. Generator Expressions - Memory-Efficient")

limit = 50_000

# List comprehension: allocates all values in memory
large_list = [n ** 2 for n in range(limit)]
# Generator expression: computes lazily on demand
large_gen = (n ** 2 for n in range(limit))

print(f"List comprehension memory  : {sys.getsizeof(large_list):,} bytes")
print(f"Generator expression memory: {sys.getsizeof(large_gen):,} bytes")

# Generator expressions work seamlessly with built-in aggregation functions
total_sum = sum(n ** 2 for n in range(1, 11))
max_square = max(n ** 2 for n in range(1, 6))
any_divisible = any(n % 7 == 0 for n in range(1, 50))

print(f"\nsum of squares(1–10) : {total_sum}")
print(f"max square(1–5)      : {max_square}")
print(f"Any number 1–49 divisible by 7: {any_divisible}")


# ----------------------------------------------------------------------
# 8. Conditional (Ternary) Expressions Inside Comprehensions
# ----------------------------------------------------------------------
section("8. Ternary Expressions Inside Comprehensions")

numbers = [-5, -3, 0, 1, 4, -2, 6, -1, 8]

# Replace negatives with 0 (Rectification / ReLU in neural networks!)
relu_output = [n if n > 0 else 0 for n in numbers]
print(f"Input numbers : {numbers}")
print(f"ReLU output   : {relu_output}")

# Label numbers as 'odd' or 'even'
parity_labels = [f"{n}:even" if n % 2 == 0 else f"{n}:odd" for n in range(1, 11)]
print(f"\nParity labels : {parity_labels}")

# Mark student performance as 'Pass' or 'Fail'
marks = [45, 78, 90, 32, 61, 55, 88]
results = ["Pass" if m >= 60 else "Fail" for m in marks]
print(f"\nMarks   : {marks}")
print(f"Results : {results}")


# ----------------------------------------------------------------------
# 9. Real-World Practical: Student Report Card Builder
# ----------------------------------------------------------------------
section("9. Real-World Practical: Automated Report Card Builder")

raw_students = [
    {"name": "Alok Choudhary",   "marks": [92, 88, 95, 90, 87]},
    {"name": "Priya Sharma",     "marks": [75, 80, 72, 68, 85]},
    {"name": "Ravi Gupta",       "marks": [45, 50, 60, 42, 55]},
    {"name": "Siddharth Verma",  "marks": [100, 98, 97, 99, 96]},
    {"name": "Nisha Patel",      "marks": [60, 65, 70, 58, 62]},
]

def grade_from_average(avg: float) -> str:
    if avg >= 90: return "A+"
    elif avg >= 80: return "A"
    elif avg >= 70: return "B"
    elif avg >= 60: return "C"
    else: return "F (Fail)"

# Build report card using dictionary comprehension
report_card = {
    student["name"]: {
        "average": round(sum(student["marks"]) / len(student["marks"]), 2),
        "highest": max(student["marks"]),
        "lowest" : min(student["marks"]),
        "grade"  : grade_from_average(sum(student["marks"]) / len(student["marks"]))
    }
    for student in raw_students
}

print("AUTO-GENERATED STUDENT REPORT CARD")
print("-" * 60)
print(f"{'Name':<22} {'Avg':>6} {'High':>5} {'Low':>5} {'Grade':>8}")
print("-" * 60)
for student_name, record in report_card.items():
    print(
        f"{student_name:<22} "
        f"{record['average']:>6} "
        f"{record['highest']:>5} "
        f"{record['lowest']:>5} "
        f"{record['grade']:>8}"
    )
print("-" * 60)

# Top performers (Grade A or better) using filtered comprehension
top_performers = {
    name: data for name, data in report_card.items()
    if data["grade"] in ("A+", "A")
}
print(f"\nTop performers (Grade A/A+): {list(top_performers.keys())}")

print("\nAll Comprehension demonstrations executed successfully!")
