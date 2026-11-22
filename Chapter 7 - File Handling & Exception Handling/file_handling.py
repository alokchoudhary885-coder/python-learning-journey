# File Handling in Python: Modes, with Statement, Reading, Writing, and File Pointers
# ===================================================================================

import os

SAMPLE_FILE = "sample_notes.txt"


# --- 1. Writing to a File ('w' mode) ---
print("--- 1. Writing to File ('w' mode) ---")
# 'w' mode creates the file if it doesn't exist, or overwrites if it does!
with open(SAMPLE_FILE, "w", encoding="utf-8") as f:
    f.write("Line 1: Python Learning Journey\n")
    f.write("Line 2: Mastering File Handling\n")
    f.writelines([
        "Line 3: Reading, Writing, and Appending\n",
        "Line 4: Always use the 'with' statement!\n"
    ])
print(f"Created and wrote 4 lines to '{SAMPLE_FILE}'.")


# --- 2. Reading from a File ('r' mode) ---
print("\n--- 2. Reading Methods ('r' mode) ---")

# Method A: read() - Reads the entire file as a single string
with open(SAMPLE_FILE, "r", encoding="utf-8") as f:
    entire_content = f.read()
print("A. entire_content via read():\n" + entire_content.strip())

# Method B: readline() - Reads one line at a time
print("\nB. readline() demo:")
with open(SAMPLE_FILE, "r", encoding="utf-8") as f:
    print("First line :", f.readline().strip())
    print("Second line:", f.readline().strip())

# Method C: Iterating line-by-line (Most memory-efficient for large files)
print("\nC. Memory-efficient line-by-line iteration:")
with open(SAMPLE_FILE, "r", encoding="utf-8") as f:
    for line_num, line in enumerate(f, start=1):
        print(f"  [{line_num}] {line.strip()}")


# --- 3. Appending to a File ('a' mode) ---
print("\n--- 3. Appending Data ('a' mode) ---")
# 'a' mode preserves existing content and writes new data at the end
with open(SAMPLE_FILE, "a", encoding="utf-8") as f:
    f.write("Line 5: Newly appended log entry\n")

with open(SAMPLE_FILE, "r", encoding="utf-8") as f:
    total_lines = f.readlines()
print(f"Total lines after append: {len(total_lines)}")
print("Last line:", total_lines[-1].strip())


# --- 4. File Pointer Manipulation (tell and seek) ---
print("\n--- 4. File Pointers (tell & seek) ---")
with open(SAMPLE_FILE, "r", encoding="utf-8") as f:
    print("Initial pointer position (tell):", f.tell())
    first_chunk = f.read(15)  # Read first 15 characters
    print(f"Read 15 chars: '{first_chunk}'")
    print("Pointer position after reading 15 chars:", f.tell())

    # seek(0): Resets the pointer back to the beginning of the file
    f.seek(0)
    print("Pointer position after seek(0):", f.tell())
    print("Re-read first line:", f.readline().strip())


# --- 5. Handling FileNotFoundError Gracefully ---
print("\n--- 5. Graceful FileNotFoundError Handling ---")
missing_file = "non_existent_data.txt"
try:
    with open(missing_file, "r", encoding="utf-8") as f:
        data = f.read()
except FileNotFoundError as err:
    print(f"Handled error: File '{missing_file}' does not exist! ({err})")


# --- 6. Cleanup of Temporary Demo File ---
if os.path.exists(SAMPLE_FILE):
    os.remove(SAMPLE_FILE)
    print(f"\n[Cleanup] Successfully removed temporary demo file '{SAMPLE_FILE}'.")
