# Chapter 7 - File Handling & Exception Handling in Python

This chapter covers robust error handling with exceptions and managing persistent file storage (reading, writing, and context managers).

## Topics Covered
- Exceptions vs Syntax Errors
- The `try`, `except`, `else`, and `finally` execution lifecycle
- Handling multiple specific exception types & built-in exceptions reference
- The `raise` keyword, custom user-defined exceptions, exception chaining (`raise ... from ...`), assertions, and custom context managers (`__enter__`, `__exit__`, `@contextmanager`)
- File Handling: `open()`, reading, writing, appending, pointer navigation (`tell`/`seek`), and `with` context managers
- JSON and CSV processing (`json.dump`/`load`, `csv.reader`/`DictWriter`)
- File system automation with `os`, `os.path`, and `pathlib.Path` (recursive `rglob`, metadata `stat()`, safe temp workspaces)
- Application Logging (`logging` module): severity levels, `StreamHandler` & `FileHandler`, custom formatters, and `logger.exception()` (`logging_module.py`)

## Files in this Chapter
- `file_handling.py`: Demonstrates file modes ('r', 'w', 'a'), line-by-line streaming, pointer manipulation (tell/seek), and cleanup.
- `file_handling.md`: 10-section comprehensive guide on file modes, the 'with' context manager, pointer offsets, and practice questions.
- `json_handling.py`: Serialization (dump/dumps), deserialization (load/loads), hotel booking records, formatting, and JSONDecodeError handling.
- `json_handling.md`: 10-section guide on JSON data type mappings, core API functions, comparison with pickle, and common mistakes.
- `csv_handling.py`: Tabular data processing using csv.reader, csv.writer, DictReader, and DictWriter.
- `csv_handling.md`: 10-section study notes on CSV processing, newline handling on Windows, and dict mapping.
- `exception_handling.py`: Demonstrates division error handling, multiple exception catching, full try-else-finally flow, raising errors, and custom exceptions.
- `exception_handling.md`: 10-section study notes on exception hierarchies, cleanup safety, best practices, and practice questions.
- `advanced_exception_handling.py`: Demonstrates exception chaining (`from`), `from None`, re-raising, `assert`, custom context managers (`__enter__`/`__exit__`, `@contextmanager`), `traceback`, and safe ATM transaction processing.
- `advanced_exception_handling.md`: 10-section advanced guide on exception chaining, assertions vs validation, context manager protocol, common pitfalls, and practice Q&As.
- `os_and_pathlib.py`: Cross-platform path joining, decomposition, `mkdir`, `read_text`/`write_text`, recursive `rglob`, and extension breakdown inside `TemporaryDirectory`.
- `os_and_pathlib.md`: 10-section guide comparing `os`/`os.path` and modern `pathlib.Path` with practice Q&As.
- `logging_module.py`: Demonstrates log levels, custom formatters, dual console+file handlers, `logger.exception()` tracebacks, and safe Windows file cleanup.
- `logging_module.md`: 10-section guide on production Python logging, lazy formatting, handler filtering, pitfalls, and practice Q&As.

## How to Run
```bash
python exception_handling.py
python advanced_exception_handling.py
```
