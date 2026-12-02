# File System Automation in Python: `os` & `pathlib` Modules

Navigating folders, checking if files exist, building cross-platform file paths, and inspecting file sizes are everyday backend and automation tasks. Python provides two built-in modules for this: the classic **`os`** module and the modern object-oriented **`pathlib`** module.

---

## 1. Definition

- **`os` & `os.path`:** Traditional procedural Python modules for interacting with the operating system (working directories, environment variables, string-based path manipulation).
- **`pathlib.Path` (Python 3.4+):** Modern, object-oriented filesystem interface where paths are `Path` objects instead of plain strings, supporting `/` joining and built-in read/write/glob methods.

---

## 2. Why Use `pathlib` Instead of Hardcoded Strings?

- **Cross-Platform Safety:** Windows uses backslashes (`\`), while Linux/macOS use forward slashes (`/`). Hardcoding `"folder\\file.txt"` breaks on Linux; `Path("folder") / "file.txt"` works everywhere automatically.
- **Cleaner Code:** `p.stem`, `p.suffix`, `p.parent`, `p.read_text()`, and `p.rglob("*.py")` replace five separate `os.path` function calls.
- **Safe Directory Creation:** `Path.mkdir(parents=True, exist_ok=True)` avoids `FileExistsError` and creates missing parent directories in one call.

---

## 3. Essential Methods & Syntax Comparison

| Task | Classic `os` / `os.path` | Modern `pathlib.Path` |
|---|---|---|
| Current directory | `os.getcwd()` | `Path.cwd()` |
| Join paths | `os.path.join("a", "b.txt")` | `Path("a") / "b.txt"` |
| Check existence | `os.path.exists(p)` | `p.exists()` |
| Is file / Is folder | `os.path.isfile(p)` / `isdir(p)` | `p.is_file()` / `p.is_dir()` |
| Filename only | `os.path.basename(p)` | `p.name` |
| Name without extension | `os.path.splitext(p)[0]` | `p.stem` |
| Extension only | `os.path.splitext(p)[1]` | `p.suffix` |
| Create nested dirs | `os.makedirs(p, exist_ok=True)` | `p.mkdir(parents=True, exist_ok=True)` |
| File size (bytes) | `os.path.getsize(p)` | `p.stat().st_size` |
| Find matching files | `os.walk(...)` / `glob` | `p.rglob("*.py")` |

---

## 4. Practical Examples

### Example 1: Inspecting Path Parts
```python
from pathlib import Path

p = Path("projects") / "python" / "report_2026.csv"
print(p.name)                  # report_2026.csv
print(p.stem)                  # report_2026
print(p.suffix)                # .csv
print(p.parent)                # projects/python (or projects\python on Windows)
print(p.with_suffix(".json"))  # projects/python/report_2026.json
```

### Example 2: Reading, Writing & Recursive Search
```python
from pathlib import Path
import tempfile

with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)
    (base / "docs").mkdir(parents=True, exist_ok=True)
    note = base / "docs" / "summary.txt"
    note.write_text("Hello pathlib!", encoding="utf-8")

    print(note.read_text(encoding="utf-8"))
    print([f.name for f in base.rglob("*.txt")])
```

---

## 5. Expected Output (`os_and_pathlib.py`)

```text
======================================================================
  1. CURRENT WORKING DIRECTORY & OS INFO
======================================================================
OS Name (nt=Windows, posix=Linux/Mac) : nt
...
======================================================================
  2. CROSS-PLATFORM PATH JOINING & DECOMPOSITION
======================================================================
os.path.join()    : projects\python\report_2026.csv
os.path.basename(): report_2026.csv
os.path.dirname() : projects\python

Path object       : projects\python\report_2026.csv
  .name           : report_2026.csv
  .stem           : report_2026
  .suffix         : .csv
  .parent         : projects\python
  .parts          : ('projects', 'python', 'report_2026.csv')
  .with_suffix()  : projects\python\report_2026.json
...
Temporary workspace cleaned up automatically? True
All os & pathlib demonstrations executed successfully!
```

---

## 6. Explanation of Key Mechanics

1. **Operator Overloading (`/`):** `Path` overloads `__truediv__` so `Path("a") / "b" / "c.py"` cleanly builds OS-specific paths without worrying about `\` vs `/`.
2. **`glob()` vs `rglob()`:** `folder.glob("*.py")` searches only immediate files in `folder`, whereas `folder.rglob("*.py")` (recursive glob) walks all nested subdirectories automatically.
3. **`tempfile.TemporaryDirectory()`:** Great for tests and demos — creates a unique temp directory and removes the directory and all its contents automatically when exiting the `with` block.

---

## 7. Important Points & Best Practices

1. **Prefer `pathlib.Path` for new Python 3 projects:** It is cleaner, less bug-prone, and standard across modern libraries.
2. **Always pass `exist_ok=True` and `parents=True` with `mkdir()`:** Prevents crashes if intermediate folders are missing or already exist.
3. **Specify `encoding="utf-8"` in `read_text()` / `write_text()`:** Windows defaults to `cp1252`, which breaks on emojis or non-ASCII text.
4. **Never build paths with raw string concatenation (`dir + "/" + file`):** Use `Path` joining instead.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| Hardcoding `"C:\\folder\\file.txt"` | Fails on Linux/macOS & escape-buggy | Use `Path("folder") / "file.txt"` |
| `os.mkdir("a/b/c")` when `a/b` missing | Raises `FileNotFoundError` | `Path("a/b/c").mkdir(parents=True, exist_ok=True)` |
| Passing `Path` to older tools expecting `str` | Rarely breaks on legacy APIs | Convert via `str(path_obj)` if needed |
| Deleting directories blindly with `rmdir()` | Raises `OSError` if directory is non-empty | Use `shutil.rmtree()` carefully or `TemporaryDirectory()` |

---

## 9. Quick Revision Cheat Sheet

```python
from pathlib import Path

p = Path("data") / "users.json"
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text('{"active": true}', encoding="utf-8")

if p.exists() and p.is_file():
    print(p.stem, p.suffix, p.stat().st_size)
```

---

## 10. Practice Questions & Answers

### Q1: What is the difference between `.name`, `.stem`, and `.suffix` on `Path("archive/notes_v1.md")`?
**Answer:** `.name` is `"notes_v1.md"`, `.stem` is `"notes_v1"`, and `.suffix` is `".md"`.

### Q2: How do you create a nested folder path `logs/2026/december` without raising an error if it already exists?
**Answer:** `Path("logs/2026/december").mkdir(parents=True, exist_ok=True)`.

### Q3: How do you recursively find all `.py` files inside the current directory using `pathlib`?
**Answer:** `list(Path.cwd().rglob("*.py"))`.

### Q4: Why is `with tempfile.TemporaryDirectory()` preferred when testing file creation scripts?
**Answer:** It isolates temporary files and guarantees automatic deletion when the block exits (even on errors), leaving the user's workspace clean.

### Q5: Write a Python snippet using `pathlib` to rename/change only the extension of `"report.txt"` to `"report.csv"` (path transformation).
```python
from pathlib import Path
old = Path("report.txt")
new = old.with_suffix(".csv")
print(new)  # report.csv
```
