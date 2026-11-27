# JSON Handling in Python: The Complete Guide

## 1. Definition
**JSON (JavaScript Object Notation)** is a lightweight, human-readable, and language-independent text format for structuring and exchanging data across computer systems.

Python includes a powerful built-in **`json` module** in the standard library that converts Python data structures (dictionaries, lists) into JSON strings/files (**Serialization / Encoding**) and parses JSON text back into native Python objects (**Deserialization / Decoding**).

---

## 2. Why We Use JSON
- **Universal API Standard:** REST APIs, microservices, and web servers transmit data almost exclusively using JSON payloads.
- **Application Configuration:** Tools like VS Code (`settings.json`), npm (`package.json`), and database exporters use JSON for persistent application state.
- **Human-Readable:** Far easier to inspect, edit, and debug than binary formats like pickle or protocol buffers.

---

## 3. Python-to-JSON Data Type Conversion Table

| Python Data Type | JSON Equivalent | Notes |
| :--- | :--- | :--- |
| `dict` | **Object** (`{}`) | Keys are converted to strings |
| `list`, `tuple` | **Array** (`[]`) | Tuples become JSON arrays |
| `str` | **String** (`""`) | Must use double quotes in JSON! |
| `int`, `float` | **Number** | Standard numeric literals |
| `True` / `False` | **`true` / `false`** | Converted to lowercase |
| `None` | **`null`** | Converted to null |

---

## 4. The 4 Core Functions of Python's `json` Module

Remember the rule: Functions ending in **`s`** work with **Strings**, while functions without **`s`** work with **Files**:

```text
               Serialization (Python -> JSON)       Deserialization (JSON -> Python)
String memory:          json.dumps(obj)                     json.loads(str)
File stream:            json.dump(obj, f)                   json.load(f)
```

| Function | Signature | Purpose |
| :--- | :--- | :--- |
| **`json.dumps()`** | `dumps(obj, indent=None)` | Serializes Python object into a formatted **JSON string**. |
| **`json.dump()`** | `dump(obj, file_pointer)` | Serializes Python object directly into an open **file**. |
| **`json.loads()`** | `loads(json_string)` | Deserializes a **JSON string** into a Python dict/list. |
| **`json.load()`** | `load(file_pointer)` | Deserializes JSON data directly from an open **file**. |

---

## 5. Formatting Options in `json.dumps()`
- **`indent=4`:** Pretty-prints the JSON with 4-space indentation for human readability.
- **`sort_keys=True`:** Sorts all dictionary keys alphabetically.
- **`separators=(',', ': ')`:** Controls punctuation spacing (useful for compact minification: `separators=(',', ':')`).

---

## 6. Practical Real-World Example: Hotel Booking Manager
```python
import json

# Simulating JSON API payload
api_response = '''
{
    "hotel": "The Oberoi",
    "city": "Bengaluru",
    "rooms_available": 12,
    "has_pool": true
}
'''

# Parse JSON string into Python dict
hotel_data = json.loads(api_response)
print("Hotel Name:", hotel_data["hotel"])
print("Pool Available?", "Yes" if hotel_data["has_pool"] else "No")

# Modify data
hotel_data["rooms_available"] -= 1

# Export to clean JSON string
updated_payload = json.dumps(hotel_data, indent=2)
print("Updated Payload:\n", updated_payload)
```

---

## 7. Comparison: `json` vs `pickle`

| Feature | `json` Module | `pickle` Module |
| :--- | :--- | :--- |
| **Data Format** | Human-readable Text (UTF-8) | Binary Byte Stream |
| **Interoperability** | Universal (works with Java, JS, Go, C#) | Python-only |
| **Security** | Safe to parse untrusted data | **Dangerous** (can execute arbitrary code) |
| **Supported Types** | Basic types (dict, list, str, int, bool) | Complex Python objects (classes, functions) |

---

## 8. Common Mistakes
1. **Using Single Quotes in JSON:**
   JSON standard strictly requires **double quotes** `""`. Single quotes `{'name': 'Alok'}` will trigger `json.decoder.JSONDecodeError`.
2. **Serializing Non-Serializable Types:**
   Sets (`set([1, 2])`) and `datetime` objects cannot be converted to JSON directly. You must convert sets to lists (`list(my_set)`) and datetimes to ISO strings (`dt.isoformat()`).
3. **Trailing Commas:**
   `{"a": 1, "b": 2,}` is valid in Python, but **invalid in JSON** and raises a parse error.

---

## 9. Quick Revision Notes
- `dump` / `load` = Files.
- `dumps` / `loads` = Strings.
- JSON keys must be double-quoted strings.
- Python `True` -> JSON `true`, `None` -> `null`.
- Handle corrupted files using `try...except json.JSONDecodeError`.

---

## 10. Practice Questions & Answers

### Q1: What is the output of `json.dumps(None)`?
**Answer:** The string `"null"`.

### Q2: How do you serialize a Python `set` into JSON?
**Answer:** Sets are not directly serializable. Convert the set to a list first:
```python
tags = {"python", "ai", "coding"}
json_str = json.dumps(list(tags))
```

### Q3: How do you minify a JSON string to minimize bandwidth?
**Answer:** Use `separators=(',', ':')` with no indentation:
```python
compact_json = json.dumps(data, separators=(',', ':'))
```

### Q4: What exception is raised when parsing invalid JSON text?
**Answer:** `json.JSONDecodeError` (which subclasses `ValueError`).

### Q5: Write a function `save_user_config(config_dict, filename)`:
```python
import json

def save_user_config(config_dict, filename="config.json"):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(config_dict, f, indent=4)
```
