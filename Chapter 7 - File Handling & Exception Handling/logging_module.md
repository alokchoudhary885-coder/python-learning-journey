# Production Logging in Python (`logging` Module)

While `print()` is great for quick learning exercises, real backend services, automation scripts, and data pipelines rely on Python's built-in **`logging`** module so messages carry timestamps, severity levels, module names, and stack traces — and can route simultaneously to console and log files.

---

## 1. Definition

- **`logging` Module:** Python's standard framework for structured diagnostic output, built around four collaborating components:
  1. **Logger:** Entry point your code calls (`logger.info(...)`, `logger.error(...)`).
  2. **Handler:** Sends log records to destinations (`StreamHandler` for console, `FileHandler` / `RotatingFileHandler` for files).
  3. **Formatter:** Controls output layout (`%(asctime)s | %(levelname)s | %(message)s`).
  4. **Level Filter:** Minimum severity threshold (`DEBUG` < `INFO` < `WARNING` < `ERROR` < `CRITICAL`).

---

## 2. Why `logging` Beats `print()`

- **Severity Filtering:** Keep detailed `DEBUG` diagnostics during development and silence them in production without deleting a single line of code.
- **Multiple Outputs at Once:** Print `INFO+` to terminal while persisting all `DEBUG+` events to disk for later auditing.
- **Automatic Context & Tracebacks:** Timestamps, function names, and full exception tracebacks (`logger.exception()`) come built in.

---

## 3. Standard Log Levels Reference

| Level | Numeric Value | When to Use |
|---|---|---|
| `DEBUG` | `10` | Detailed internal state for diagnosing bugs |
| `INFO` | `20` | Normal milestone confirmations ("Server started", "Job done") |
| `WARNING` | `30` | Unexpected/degraded condition; app still works (Default root level!) |
| `ERROR` | `40` | Operation failed and could not complete |
| `CRITICAL` | `50` | Severe failure threatening the entire application |

---

## 4. Practical Examples

### Example 1: Quick Setup with `basicConfig`
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(message)s",
)
logging.info("Pipeline started cleanly.")
logging.warning("Disk space below 15%%.")
```

### Example 2: Capturing Tracebacks Automatically
```python
try:
    ratio = 10 / 0
except ZeroDivisionError:
    logger.exception("Calculation failed")  # Logs ERROR + full traceback!
```

---

## 5. Expected Output (`logging_module.py`)

```text
======================================================================
  1. PYTHON LOGGING SEVERITY LEVELS
======================================================================
  DEBUG      -> numeric weight: 10
  INFO       -> numeric weight: 20
  WARNING    -> numeric weight: 30
  ERROR      -> numeric weight: 40
  CRITICAL   -> numeric weight: 50

======================================================================
  2. CUSTOM LOGGER, FORMATTER, STREAMHANDLER & FILEHANDLER
======================================================================
2026-12-07 23:05:00 | payment_service | INFO     | Payment session started for user_id=402
2026-12-07 23:05:00 | payment_service | WARNING  | Retry attempt #1 took 850ms (high latency)
...
```

---

## 6. Explanation of Key Mechanics

1. **Both Logger Level AND Handler Level Apply:**
   A log event passes the **Logger's** level first, then passes each **Handler's** level. If `logger.setLevel(INFO)` is set, setting `file_handler.setLevel(DEBUG)` still won't emit `DEBUG` logs because the logger filtered them out first! Always set `logger.setLevel(DEBUG)` when handlers want granular levels.
2. **Lazy `%s` Formatting vs f-Strings:**
   Writing `logger.debug("User %s payload %s", uid, data)` skips string interpolation completely when `DEBUG` is disabled, saving CPU on hot paths — unlike `logger.debug(f"User {uid}...")` which builds the string every time.
3. **`logger.propagate = False`:**
   Prevents custom module loggers from echoing the same message again through Python's root logger.

---

## 7. Important Points & Best Practices

1. **Use `logging.getLogger(__name__)` in modules** instead of calling root `logging.info(...)` directly so logs show the exact source module.
2. **Call `logger.exception()` only inside an `except` block** so Python has an active exception traceback to attach.
3. **Never log passwords, tokens, or credit card numbers!** Mask sensitive values first.
4. **Close `FileHandler` on teardown** (especially on Windows) before removing/rotating log files.

---

## 8. Common Mistakes & Pitfalls

| Mistake | Problem | Fix |
|---|---|---|
| Calling `logger.info()` without configuring level | `DEBUG` and `INFO` silently vanish (default is `WARNING`) | Set `level=logging.INFO` or `DEBUG` |
| `logger.setLevel(WARNING)` with `file_handler.setLevel(DEBUG)` | File still gets zero `DEBUG` logs | Set logger to lowest level (`DEBUG`), filter per handler |
| Using f-strings in high-volume `DEBUG` logs | Wastes CPU formatting unused strings | Use lazy args: `logger.debug("x=%s", x)` |
| Calling `logging.basicConfig()` multiple times | Subsequent calls are ignored if root already has handlers | Configure once at app startup or create named loggers |

---

## 9. Quick Revision Notes

- Levels: `DEBUG (10) < INFO (20) < WARNING (30) < ERROR (40) < CRITICAL (50)`.
- Default root level: **`WARNING`**.
- `logger.exception("msg")` == `logger.error("msg", exc_info=True)`.
- Best logger name in libraries/modules: `logging.getLogger(__name__)`.

---

## 10. Practice Questions & Answers

### Q1: Why did `logging.info("Started")` print nothing in a fresh Python script?
**Answer:** By default, the root logger's threshold is `WARNING (30)`, so `INFO (20)` and `DEBUG (10)` messages are suppressed until you configure `logging.basicConfig(level=logging.INFO)`.

### Q2: What is the difference between `logger.error("Failed")` and `logger.exception("Failed")`?
**Answer:** Both log at `ERROR` severity, but `logger.exception()` automatically appends the full exception stack trace (`exc_info=True`) when called inside an `except` block.

### Q3: Why is `logger.debug("User %s", uid)` preferred over `logger.debug(f"User {uid}")`?
**Answer:** `%s` lazy formatting defers string interpolation until the logger confirms `DEBUG` is enabled, avoiding wasted formatting work in production.

### Q4: If a logger has level `INFO` and its `FileHandler` has level `DEBUG`, will `DEBUG` logs reach the file?
**Answer:** No — messages are filtered by the logger's threshold *before* reaching any handler. Set `logger.setLevel(logging.DEBUG)` first.

### Q5: Write a 5-line snippet to log both `INFO` messages and exceptions using `logging.getLogger(__name__)`.
```python
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(name)s:%(message)s")
log = logging.getLogger(__name__)
log.info("App initialized")
```
