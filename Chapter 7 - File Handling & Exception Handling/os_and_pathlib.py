"""
Chapter 7 - File Handling & Exception Handling: os & pathlib Modules
==================================================================
Demonstrates cross-platform filesystem management in Python using both
the classic 'os'/'os.path' module and modern object-oriented 'pathlib.Path':
1. Current Working Directory & Environment Info (os.getcwd, Path.cwd)
2. Cross-Platform Path Joining & Decomposition (name, stem, suffix, parent)
3. Creating Nested Directories & Files Safely (TemporaryDirectory cleanup)
4. Reading & Writing Text Directly via Path.write_text / read_text
5. Listing Directory Contents & Recursive Pattern Globbing (*.txt, *.py)
6. Checking File/Folder Existence & File Metadata (stat().st_size)
7. Practical Organizer: Categorizing Files by Extension

Author: Alok Choudhary
Repository: python-learning-journey
"""

import os
from pathlib import Path
import tempfile


def section(title: str) -> None:
    print(f"\n{'=' * 70}")
    print(f"  {title.upper()}")
    print(f"{'=' * 70}")


# ----------------------------------------------------------------------
# 1. Working Directory & Platform Basics
# ----------------------------------------------------------------------
section("1. Current Working Directory & OS Info")

print(f"OS Name (nt=Windows, posix=Linux/Mac) : {os.name}")
print(f"Current dir via os.getcwd()          : {os.getcwd()}")
print(f"Current dir via Path.cwd()           : {Path.cwd()}")
print(f"User Home directory via Path.home()  : {Path.home()}")


# ----------------------------------------------------------------------
# 2. Path Joining & Path Component Inspection
# ----------------------------------------------------------------------
section("2. Cross-Platform Path Joining & Decomposition")

# Classic os.path approach (string-based)
classic_path = os.path.join("projects", "python", "report_2026.csv")
print(f"os.path.join()    : {classic_path}")
print(f"os.path.basename(): {os.path.basename(classic_path)}")
print(f"os.path.dirname() : {os.path.dirname(classic_path)}")

# Modern pathlib approach (object-oriented with '/' operator)
modern_path = Path("projects") / "python" / "report_2026.csv"
print(f"\nPath object       : {modern_path}")
print(f"  .name           : {modern_path.name}")
print(f"  .stem           : {modern_path.stem}")
print(f"  .suffix         : {modern_path.suffix}")
print(f"  .parent         : {modern_path.parent}")
print(f"  .parts          : {modern_path.parts}")
print(f"  .with_suffix()  : {modern_path.with_suffix('.json')}")


# ----------------------------------------------------------------------
# 3. Safe Directory Creation, Writing, Globbing & Cleanup
# ----------------------------------------------------------------------
section("3. Directory Operations Inside Isolated Temporary Workspace")

# TemporaryDirectory guarantees automatic cleanup on exit (zero leftover files!)
with tempfile.TemporaryDirectory() as tmp_dir:
    workspace = Path(tmp_dir)
    print(f"Temporary workspace created at: {workspace}")

    # Create nested subdirectories
    notes_dir = workspace / "study" / "notes"
    code_dir = workspace / "study" / "scripts"
    notes_dir.mkdir(parents=True, exist_ok=True)
    code_dir.mkdir(parents=True, exist_ok=True)

    # Write files cleanly using Path.write_text()
    (notes_dir / "python_intro.md").write_text("# Python Intro\nGreat language!", encoding="utf-8")
    (notes_dir / "oop_guide.md").write_text("# OOP Guide\nClasses and objects.", encoding="utf-8")
    (code_dir / "hello.py").write_text("print('Hello from pathlib!')\n", encoding="utf-8")
    (code_dir / "calc.py").write_text("print(2 + 2)\n", encoding="utf-8")
    (workspace / "summary.txt").write_text("Top level summary file.", encoding="utf-8")

    # Verify existence & type checks
    target_file = code_dir / "hello.py"
    print(f"\nTarget file exists? {target_file.exists()}")
    print(f"Is file?            {target_file.is_file()}")
    print(f"Is directory?       {notes_dir.is_dir()}")
    print(f"File size (bytes):  {target_file.stat().st_size}")

    # Read content back
    content = (notes_dir / "python_intro.md").read_text(encoding="utf-8")
    print(f"\nRead from python_intro.md:\n  {content.splitlines()[0]} | {content.splitlines()[1]}")

    # Listing immediate entries via os.listdir vs Path.iterdir
    print(f"\nos.listdir(study): {sorted(os.listdir(workspace / 'study'))}")

    # Recursive globbing with rglob()
    all_md = sorted(p.name for p in workspace.rglob("*.md"))
    all_py = sorted(p.name for p in workspace.rglob("*.py"))
    print(f"Recursive *.md files : {all_md}")
    print(f"Recursive *.py files : {all_py}")

    # ------------------------------------------------------------------
    # 4. Practical Example: Extension Summary Counter
    # ------------------------------------------------------------------
    section("4. Practical File Extension Breakdown")
    ext_summary: dict[str, int] = {}
    for item in workspace.rglob("*"):
        if item.is_file():
            ext = item.suffix or "<no_ext>"
            ext_summary[ext] = ext_summary.get(ext, 0) + 1

    for ext, count in sorted(ext_summary.items()):
        print(f"  Extension '{ext}': {count} file(s)")

print(f"\nTemporary workspace cleaned up automatically? {not Path(tmp_dir).exists()}")
print("All os & pathlib demonstrations executed successfully!")
