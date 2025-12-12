#!/usr/bin/env python3
"""
Safe Python formatter that applies minimal, non-breaking formatting:
- Remove trailing whitespace
- Ensure consistent file endings (single newline)
- Normalize blank line sequences (max 2 consecutive blank lines)
"""

import ast
import sys
from pathlib import Path
from typing import List, Tuple


def safe_format_file(filepath: Path) -> Tuple[bool, str]:
    """
    Apply safe formatting to a Python file.
    Returns (success, message)
    """
    try:
        # Read file
        with open(filepath, 'r', encoding='utf-8') as f:
            original_content = f.read()

        # Check if it's valid Python first
        try:
            ast.parse(original_content)
        except SyntaxError as e:
            return True, f"Skipped (syntax error: {e})"

        # Apply safe formatting
        lines = original_content.split('\n')
        formatted_lines = []

        # Remove trailing whitespace from each line
        for line in lines:
            formatted_lines.append(line.rstrip())

        # Remove excessive blank lines at the end
        while formatted_lines and formatted_lines[-1] == '':
            formatted_lines.pop()

        # Limit consecutive blank lines to 2
        result_lines = []
        blank_count = 0

        for line in formatted_lines:
            if line == '':
                blank_count += 1
                if blank_count <= 2:
                    result_lines.append(line)
            else:
                blank_count = 0
                result_lines.append(line)

        # Add single newline at end of file
        formatted_content = '\n'.join(result_lines) + '\n'

        # Write back if changed
        if formatted_content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(formatted_content)
            return True, "Formatted"
        else:
            return True, "No changes needed"

    except Exception as e:
        return False, f"Error: {str(e)}"


def find_python_files(root_dir: Path) -> List[Path]:
    """Find all Python files in the repository."""
    python_files = []

    # Exclude patterns
    exclude_patterns = [
        ".git", ".venv", "venv", "__pycache__", "node_modules",
        ".eggs", ".tox", "build", "dist", "cdk.out", ".mypy_cache"
    ]

    for py_file in root_dir.rglob("*.py"):
        # Check if file is in excluded directory
        if any(pattern in py_file.parts for pattern in exclude_patterns):
            continue
        python_files.append(py_file)

    return sorted(python_files)


def main():
    """Main function to format all Python files safely."""
    repo_root = Path(__file__).parent
    print(f"Scanning for Python files in: {repo_root}")
    print("=" * 80)

    python_files = find_python_files(repo_root)

    if not python_files:
        print("No Python files found.")
        return 0

    print(f"Found {len(python_files)} Python files")
    print("Applying safe formatting (trailing whitespace, blank lines)...")
    print("-" * 80)

    formatted_count = 0
    unchanged_count = 0
    error_count = 0
    skipped_count = 0

    for i, filepath in enumerate(python_files, 1):
        if i % 100 == 0:
            print(f"Progress: {i}/{len(python_files)} files processed...")

        success, message = safe_format_file(filepath)

        if success:
            if "Formatted" in message:
                formatted_count += 1
            elif "Skipped" in message:
                skipped_count += 1
                print(f"  ⊙ {filepath.relative_to(repo_root)}: {message}")
            else:
                unchanged_count += 1
        else:
            error_count += 1
            print(f"  ✗ {filepath.relative_to(repo_root)}: {message}")

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total files found: {len(python_files)}")
    print(f"Successfully formatted: {formatted_count}")
    print(f"No changes needed: {unchanged_count}")
    print(f"Skipped (syntax errors): {skipped_count}")
    print(f"Errors: {error_count}")

    if error_count > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
