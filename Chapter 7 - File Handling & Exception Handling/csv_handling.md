# CSV File Handling in Python: The Complete Guide

## 1. Definition
**CSV (Comma-Separated Values)** is a standard plain-text format for storing tabular data (numbers and text) where each line corresponds to a record and fields within a record are separated by commas or other delimiters.

Python includes a powerful built-in **`csv` module** in the standard library for parsing, writing, and manipulating CSV files without needing external libraries.

---

## 2. Why We Use CSV Files
- **Tabular Data Interchange:** Universal compatibility with spreadsheets (Microsoft Excel, Google Sheets) and relational databases (SQL).
- **Lightweight & Fast:** Minimal formatting overhead compared to XML or JSON for large uniform tabular datasets.
- **Data Science Gateway:** Core dataset format for pandas, machine learning, and data analytics.

---

## 3. The 4 Key Tools in Python's `csv` Module

| Tool | Purpose | Output Format |
| :--- | :--- | :--- |
| **`csv.reader(f)`** | Reads rows sequentially | Returns each row as a **Python list** of strings |
| **`csv.writer(f)`** | Writes rows sequentially | Accepts a list or tuple of values |
| **`csv.DictReader(f)`** | Reads rows using header labels | Returns each row as a **Python dictionary** |
| **`csv.DictWriter(f)`** | Writes dictionaries by column names | Accepts dictionaries matching `fieldnames` |

---

## 4. Syntax & The `newline=""` Requirement on Windows

When opening files for writing with the `csv` module, always pass `newline=""`:
```python
with open("data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
```
> [!IMPORTANT]
> If `newline=""` is omitted on Windows, Python's default newline translation adds an extra carriage return `\r`, resulting in **blank empty lines between every row**!

---

## 5. Working with `DictReader` and `DictWriter`

### Reading with `DictReader`:
```python
with open("users.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        # Access columns by header name instead of integer indices!
        print(row["name"], row["email"])
```

### Writing with `DictWriter`:
```python
fieldnames = ["id", "name", "role"]
with open("users.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()  # Writes column headers
    writer.writerow({"id": 1, "name": "Alok", "role": "Developer"})
```

---

## 6. Custom Delimiters (TSV, Pipe-separated)
The `csv` module works with any delimiter using the `delimiter` parameter:
```python
# Reading Tab-Separated Values (TSV)
reader = csv.reader(f, delimiter="\t")

# Reading Pipe-Separated Values (|)
reader = csv.reader(f, delimiter="|")
```

---

## 7. Comparison: `csv.reader` vs `csv.DictReader`

| Feature | `csv.reader` | `csv.DictReader` |
| :--- | :--- | :--- |
| **Row Representation** | `['101', 'Alok', '75000']` (List) | `{'id': '101', 'name': 'Alok', ...}` (Dict) |
| **Column Access** | By index: `row[1]` | By name: `row['name']` |
| **Resilience to Column Reordering** | Low (breaks if column order shifts) | **High** (works regardless of order) |
| **Memory Overhead** | Extremely low | Slightly higher due to dictionary keys |

---

## 8. Common Mistakes
1. **Forgetting `newline=""` on Windows:**
   Causes empty lines between rows when writing CSV files.
2. **Treating numerical values as numbers directly:**
   `csv.reader` and `DictReader` always return **strings**! You must explicitly cast numbers (`int(row['age'])` or `float(row['salary'])`).
3. **Skipping header row manually when using `DictReader`:**
   `DictReader` automatically consumes the first row as keys. Calling `next(dict_reader)` skips the first *data* row!

---

## 9. Quick Revision Notes
- Always open CSV files with `newline=""` and `encoding="utf-8"`.
- Use `csv.writer.writerow()` for single rows and `writerows()` for batches.
- Prefer `DictReader` and `DictWriter` for readable, maintainable code.
- Custom delimiters use `delimiter=','`, `delimiter=';'`, or `delimiter='\t'`.

---

## 10. Practice Questions & Answers

### Q1: How do you extract only the header row from a `csv.reader` object?
**Answer:**
Using `next(reader)`:
```python
with open("data.csv", "r") as f:
    reader = csv.reader(f)
    headers = next(reader)
```

### Q2: Why does `csv.DictReader` return string values for numbers?
**Answer:** CSV format does not preserve data types. Everything in a text-based CSV is raw text. The programmer must convert types explicitly using `int()` or `float()`.

### Q3: What happens if a dictionary passed to `DictWriter.writerow()` has an extra key not listed in `fieldnames`?
**Answer:** It raises a `ValueError: dict contains fields not in fieldnames` (unless `extrasaction='ignore'` is specified).

### Q4: How do you handle commas within a data field (e.g. `"Jaipur, Rajasthan"`)?
**Answer:** The `csv` module handles this automatically by wrapping fields containing commas in quotation marks `""`.

### Q5: Write a function to calculate the average salary from an `employees.csv` file using `DictReader`:
```python
import csv

def get_average_salary(csv_filename):
    total = 0.0
    count = 0
    with open(csv_filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += float(row["salary"])
            count += 1
    return total / count if count > 0 else 0.0
```
