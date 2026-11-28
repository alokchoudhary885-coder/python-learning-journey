# CSV File Processing in Python: csv.reader, csv.writer, DictReader, and DictWriter
# ===================================================================================

import csv
import os

CSV_FILE = "employees.csv"


# --- 1. Writing to a CSV File using csv.writer ---
print("--- 1. Writing CSV using csv.writer ---")
headers = ["EmpID", "Name", "Department", "Salary"]
data = [
    [101, "Alok Choudhary", "Engineering", 75000],
    [102, "Ayush Sharma", "Marketing", 55000],
    [103, "Priya Verma", "Data Science", 85000],
    [104, "Rahul Singh", "HR", 48000]
]

# newline="" prevents extra blank lines on Windows
with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)       # Write header row
    writer.writerows(data)         # Write multiple data rows

print(f"Created '{CSV_FILE}' with {len(data)} employee records.")


# --- 2. Reading a CSV File using csv.reader ---
print("\n--- 2. Reading CSV using csv.reader ---")
with open(CSV_FILE, "r", encoding="utf-8") as f:
    reader = csv.reader(f)
    header = next(reader)  # Reads and extracts header row
    print("Columns:", header)
    for row in reader:
        emp_id, name, dept, salary = row
        print(f"  ID: {emp_id} | Name: {name:<16} | Dept: {dept:<14} | Salary: Rs. {salary}")


# --- 3. Using csv.DictReader (Reading Rows as Dictionaries) ---
print("\n--- 3. Reading CSV as Dictionaries (csv.DictReader) ---")
# DictReader automatically maps each row to header keys!
with open(CSV_FILE, "r", encoding="utf-8") as f:
    dict_reader = csv.DictReader(f)
    total_payroll = 0
    high_earners = []

    for row in dict_reader:
        salary_val = float(row["Salary"])
        total_payroll += salary_val
        if salary_val >= 60000:
            high_earners.append(row["Name"])

    print(f"Total Department Payroll: Rs. {total_payroll:,.2f}")
    print("High Earners (>= 60k):", ", ".join(high_earners))


# --- 4. Using csv.DictWriter (Writing Dictionaries to CSV) ---
print("\n--- 4. Writing Dictionaries (csv.DictWriter) ---")
DICT_CSV = "products.csv"
fieldnames = ["product_id", "product_name", "price", "stock"]

product_records = [
    {"product_id": "P01", "product_name": "Mechanical Keyboard", "price": 3500.0, "stock": 15},
    {"product_id": "P02", "product_name": "Wireless Mouse", "price": 1200.0, "stock": 40},
    {"product_id": "P03", "product_name": "USB-C Hub", "price": 1800.0, "stock": 25}
]

with open(DICT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()           # Automatically writes header row
    writer.writerows(product_records)

print(f"Created '{DICT_CSV}' using DictWriter.")

# Verify contents of DICT_CSV
with open(DICT_CSV, "r", encoding="utf-8") as f:
    for line in f:
        print(" ", line.strip())


# --- 5. Cleanup Temporary CSV Demo Files ---
for temp_file in [CSV_FILE, DICT_CSV]:
    if os.path.exists(temp_file):
        os.remove(temp_file)
print(f"\n[Cleanup] Successfully removed temporary demo files.")
