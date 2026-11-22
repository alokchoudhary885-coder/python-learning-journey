# File Handling in Python: The Complete Guide

## 1. Definition
**File Handling** is the process of creating, opening, reading, writing, appending, and closing files stored on a computer's disk using Python's built-in functions.

Python treats files as either **Text files** (`.txt`, `.py`, `.csv`, `.json`) encoded in characters or **Binary files** (`.png`, `.pdf`, `.mp3`) stored in raw bytes.

---

## 2. Why We Use File Handling
- **Data Persistence:** Variables in Python memory disappear as soon as a script terminates. File handling allows programs to save data permanently on the hard drive.
- **Log Keeping:** Applications log errors, transactions, and user activity to files for monitoring and debugging.
- **Data Ingestion:** Processing datasets (CSV, JSON, XML) for data science and analysis pipelines.

---

## 3. File Access Modes Reference

| Mode | Meaning | What Happens if File Exists? | What Happens if Missing? |
| :---: | :--- | :--- | :--- |
| **`'r'`** | Read only (Default) | Opens from beginning for reading. | Raises `FileNotFoundError`. |
| **`'w'`** | Write only | **Truncates (erases)** entire existing content! | Creates a new file. |
| **`'a'`** | Append only | Pointer placed at the **end**; preserves existing data. | Creates a new file. |
| **`'x'`** | Exclusive creation | Raises `FileExistsError` (fails safely). | Creates a new file. |
| **`'r+'`** | Read and Write | Opens from beginning; overwrites existing characters. | Raises `FileNotFoundError`. |
| **`'w+'`** | Write and Read | Truncates entire file and allows reading. | Creates a new file. |
| **`'rb'` / `'wb'`** | Binary Read / Write | Works with raw bytes (images, PDFs, audio). | As above. |

---

## 4. The `with` Statement (Context Manager)

### Traditional Way (Risky):
```python
f = open("data.txt", "r")
content = f.read()
f.close()  # ❌ If an error occurs during f.read(), f.close() is never called!
```

### The Pythonic `with` Statement:
```python
with open("data.txt", "r", encoding="utf-8") as f:
    content = f.read()
# ✅ File is automatically closed when block exits, even on unexpected errors!
```

---

## 5. Reading & Writing Techniques

### Reading:
- **`f.read([size])`:** Reads entire file as a single string (or first `size` bytes).
- **`f.readline()`:** Reads one single line including `\n`.
- **`f.readlines()`:** Reads all lines and returns a Python list of strings.
- **`for line in f:`:** Best practice for large files; streams line-by-line without overloading RAM.

### Writing:
- **`f.write(string)`:** Writes a string to the file (does not auto-append newline `\n`).
- **`f.writelines(list_of_strings)`:** Writes multiple lines from an iterable.

---

## 6. File Pointer Manipulation (`tell()` & `seek()`)

Python tracks where it is currently reading or writing using a **file pointer**:
- **`f.tell()`:** Returns the current byte offset position of the pointer.
- **`f.seek(offset, whence=0)`:** Moves the file pointer:
  - `whence=0` (default): Offset relative to the beginning of the file.
  - `whence=1`: Offset relative to the current pointer position.
  - `whence=2`: Offset relative to the end of the file.

```python
with open("file.txt", "r") as f:
    f.read(10)      # Advances pointer to byte 10
    print(f.tell()) # 10
    f.seek(0)       # Resets pointer back to beginning
```

---

## 7. Comparison: `'w'` mode vs `'a'` mode

| Feature | `'w'` Mode | `'a'` Mode |
| :--- | :--- | :--- |
| **Existing Content** | **Overwritten / Erased** | **Preserved intact** |
| **Pointer Position** | Beginning of file (offset `0`) | End of file |
| **Primary Use Case** | Generating a fresh report | Adding log entries or chat history |

---

## 8. Common Mistakes
1. **Accidentally using `'w'` instead of `'a'`:**
   Using `'w'` when you meant to append erases the entire file permanently without warning!
2. **Missing `encoding="utf-8"`:**
   On Windows, Python may default to system encoding (`cp1252`), corrupting Hindi, emoji, or non-ASCII characters. Always specify `encoding="utf-8"`.
3. **Assuming `write()` adds newlines:**
   `f.write("Hello")` followed by `f.write("World")` results in `"HelloWorld"`. You must explicitly add `\n`.

---

## 9. Quick Revision Notes
- Always use the `with open(...) as f:` context manager.
- `'r'` = read, `'w'` = overwrite, `'a'` = append, `'x'` = safe create.
- `f.tell()` finds current pointer position; `f.seek(0)` rewinds to start.
- Stream large files using `for line in f:`.
- Wrap file reads in `try...except FileNotFoundError`.

---

## 10. Practice Questions & Answers

### Q1: How do you count the total number of lines in a text file?
**Answer:**
```python
with open("sample.txt", "r", encoding="utf-8") as f:
    line_count = sum(1 for _ in f)
print("Total lines:", line_count)
```

### Q2: What does `open("file.txt", "x")` do if `file.txt` already exists?
**Answer:** It raises a `FileExistsError`. Mode `'x'` guarantees that the operation only proceeds if the file is brand new.

### Q3: Why is iterating over `f` better than using `f.readlines()` for large files?
**Answer:** `f.readlines()` reads the entire file into memory as a list of strings at once, which can crash your system (Out Of Memory) on multi-gigabyte files. Iterating `for line in f:` uses a generator-like buffer, keeping memory usage constant ($O(1)$ memory).

### Q4: How do you read a file from the 20th character onwards?
**Answer:**
```python
with open("sample.txt", "r", encoding="utf-8") as f:
    f.seek(20)
    remaining_text = f.read()
```

### Q5: Write a function `append_log(message)` that adds a timestamped log to `app.log`:
```python
from datetime import datetime

def append_log(message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("app.log", "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")
```
