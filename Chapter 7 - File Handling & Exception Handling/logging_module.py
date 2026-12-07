"""
Chapter 7 - File Handling & Exception Handling: Python 'logging' Module
=======================================================================
Demonstrates production-grade application logging in Python instead of raw print():
1. Standard 5 Log Severity Levels (DEBUG, INFO, WARNING, ERROR, CRITICAL)
2. Custom Loggers, Handlers (StreamHandler & FileHandler) & Formatters
3. Filtering Noise by Adjusting Logger & Handler Levels
4. Automatic Exception Traceback Capture via logger.exception()
5. Safe Log File Verification & Cleanup Inside TemporaryDirectory (Windows-safe)

Author: Alok Choudhary
Repository: python-learning-journey
"""

import logging
from pathlib import Path
import sys
import tempfile


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Numeric Severity Levels Overview
# ----------------------------------------------------------------------
section("1. Python Logging Severity Levels")

levels = [
    ("DEBUG", logging.DEBUG),
    ("INFO", logging.INFO),
    ("WARNING", logging.WARNING),
    ("ERROR", logging.ERROR),
    ("CRITICAL", logging.CRITICAL),
]
for name, numeric in levels:
    print(f"  {name:<10} -> numeric weight: {numeric}")


# ----------------------------------------------------------------------
# 2. Custom Logger with Console + File Handlers & Formatter
# ----------------------------------------------------------------------
section("2. Custom Logger, Formatter, StreamHandler & FileHandler")

with tempfile.TemporaryDirectory() as tmp_dir:
    log_file = Path(tmp_dir) / "app_events.log"

    logger = logging.getLogger("payment_service")
    logger.setLevel(logging.DEBUG)
    logger.propagate = False  # Avoid duplicate output on root logger

    formatter = logging.Formatter(
        fmt="%(asctime)s | %(name)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Handler 1: Console (shows INFO and above)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # Handler 2: File (records EVERYTHING from DEBUG and above)
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(formatter)

    logger.addHandler(console_handler)
    logger.addHandler(file_handler)

    try:
        # --------------------------------------------------------------
        # 3. Logging Events at All Levels + Lazy % Formatting
        # --------------------------------------------------------------
        user_id = 402
        logger.debug("Validating payload schema for user_id=%s", user_id)  # File only!
        logger.info("Payment session started for user_id=%s", user_id)
        logger.warning("Retry attempt #1 took 850ms (high latency)")
        logger.error("Gateway returned HTTP 502 for transaction TXN-99")
        logger.critical("Database primary node unreachable — failing over!")

        # --------------------------------------------------------------
        # 4. Logging Exceptions with Full Stack Trace
        # --------------------------------------------------------------
        section("3. Capturing Stack Traces via logger.exception()")
        try:
            _ = 100 / 0
        except ZeroDivisionError:
            # logger.exception() logs at ERROR level AND automatically attaches traceback
            logger.exception("Unhandled arithmetic error during fee calculation")

    finally:
        # Always detach & close FileHandler before TemporaryDirectory cleanup on Windows
        logger.removeHandler(console_handler)
        logger.removeHandler(file_handler)
        file_handler.close()

    # Read back the written log file to confirm DEBUG lines were persisted too
    section("4. Inspecting Written Log File Contents")
    written_lines = log_file.read_text(encoding="utf-8").splitlines()
    print(f"Total log lines written to disk: {len(written_lines)}")
    print(f"First line (DEBUG captured only in file):\n  {written_lines[0]}")

print("\nAll Logging module demonstrations executed successfully!")
