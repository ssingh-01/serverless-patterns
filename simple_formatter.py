#!/usr/bin/env python3
"""
Simple Python formatter that applies basic Black-style formatting rules.
This is a fallback when Black and isort are not available.
"""

from pathlib import Path
from typing import List, Tuple
import ast
import re
import sys


def normalize_imports(content: str) -> str:
    """
    Basic import sorting following isort/Black principles:
    1. Standard library imports
    2. Third-party imports
    3. Local imports
    Separated by blank lines.
    """
    lines = content.split('\n')

    # Find import blocks
    import_lines = []
    other_lines = []
    in_import_block = False
    import_block_start = -1

    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith(('import ', 'from ')) and not stripped.startswith('#'):
            if not in_import_block:
                in_import_block = True
                import_block_start = i
            import_lines.append((i, line))
        elif in_import_block and stripped == '':
            # Blank line within imports
            continue
        elif in_import_block and stripped and not stripped.startswith('#'):
            # End of import block
            in_import_block = False
        else:
            other_lines.append((i, line))

    if not import_lines:
        return content

    # Categorize imports
    stdlib_imports = []
    third_party_imports = []
    local_imports = []

    stdlib_modules = {
        'abc', 'argparse', 'ast', 'asyncio', 'base64', 'collections', 'concurrent',
        'configparser', 'copy', 'csv', 'dataclasses', 'datetime', 'decimal', 'enum',
        'functools', 'glob', 'hashlib', 'http', 'io', 'itertools', 'json', 'logging',
        'math', 'os', 'pathlib', 'pickle', 're', 'shutil', 'socket', 'sqlite3',
        'statistics', 'string', 'subprocess', 'sys', 'tempfile', 'threading', 'time',
        'typing', 'unittest', 'urllib', 'uuid', 'warnings', 'xml', 'zipfile'
    }

    for idx, line in import_lines:
        stripped = line.strip()

        # Determine module name
        if stripped.startswith('import '):
            module = stripped.split()[1].split('.')[0].split(',')[0]
        elif stripped.startswith('from '):
            parts = stripped.split()
            if len(parts) > 1:
                module = parts[1].split('.')[0]
            else:
                module = ''
        else:
            module = ''

        # Categorize
        if module.startswith('.'):
            local_imports.append(line)
        elif module in stdlib_modules or module.startswith('__'):
            stdlib_imports.append(line)
        else:
            third_party_imports.append(line)

    # Sort each category
    stdlib_imports.sort()
    third_party_imports.sort()
    local_imports.sort()

    # Reconstruct import block
    new_imports = []
    if stdlib_imports:
        new_imports.extend(stdlib_imports)
        if third_party_imports or local_imports:
            new_imports.append('')
    if third_party_imports:
        new_imports.extend(third_party_imports)
        if local_imports:
            new_imports.append('')
    if local_imports:
        new_imports.extend(local_imports)

    # Reconstruct file
    if import_lines:
        first_import_idx = import_lines[0][0]
        last_import_idx = import_lines[-1][0]

        # Build new content
        new_lines = []
        for i, line in enumerate(lines):
            if i < first_import_idx:
                new_lines.append(line)
            elif i == first_import_idx:
                new_lines.extend(new_imports)
            elif i > last_import_idx:
                new_lines.append(line)

        return '\n'.join(new_lines)

    return content


def normalize_whitespace(content: str) -> str:
    """Apply basic whitespace normalization."""
    lines = content.split('\n')
    normalized_lines = []

    for line in lines:
        # Remove trailing whitespace
        line = line.rstrip()
        normalized_lines.append(line)

    # Ensure file ends with single newline
    while normalized_lines and normalized_lines[-1] == '':
        normalized_lines.pop()

    # Remove excessive blank lines (max 2 consecutive)
    result_lines = []
    blank_count = 0

    for line in normalized_lines:
        if line == '':
            blank_count += 1
            if blank_count <= 2:
                result_lines.append(line)
        else:
            blank_count = 0
            result_lines.append(line)

    return '\n'.join(result_lines) + '\n'


def format_python_file(filepath: Path) -> Tuple[bool, str]:
    """
    Format a Python file with basic formatting rules.
    Returns (success, message)
    """
    try:
        # Read file
        with open(filepath, 'r', encoding='utf-8') as f:
            original_content = f.read()

        # Check if it's valid Python
        try:
            ast.parse(original_content)
        except SyntaxError as e:
            return False, f"Syntax error: {e}"

        # Apply formatting
        formatted_content = original_content

        # Normalize imports
        formatted_content = normalize_imports(formatted_content)

        # Normalize whitespace
        formatted_content = normalize_whitespace(formatted_content)

        # Write back if changed
        if formatted_content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(formatted_content)
            return True, "Formatted"
        else:
            return True, "Already formatted"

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
    """Main function to format all Python files."""
    repo_root = Path(__file__).parent
    print(f"Scanning for Python files in: {repo_root}")
    print("=" * 80)

    python_files = find_python_files(repo_root)

    if not python_files:
        print("No Python files found.")
        return 0

    print(f"Found {len(python_files)} Python files")
    print("Applying basic formatting (import sorting, whitespace normalization)...")
    print("-" * 80)

    formatted_count = 0
    unchanged_count = 0
    error_count = 0

    for i, filepath in enumerate(python_files, 1):
        if i % 100 == 0:
            print(f"Progress: {i}/{len(python_files)} files processed...")

        success, message = format_python_file(filepath)

        if success:
            if "Formatted" in message:
                formatted_count += 1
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
    print(f"Already formatted: {unchanged_count}")
    print(f"Errors: {error_count}")

    if error_count > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
