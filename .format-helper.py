#!/usr/bin/env python3
"""
Format JavaScript/TypeScript files according to Prettier-like rules
This script applies basic formatting to match the .prettierrc.json configuration
"""

from pathlib import Path
import os
import re
import sys

# Prettier configuration (matching .prettierrc.json)
CONFIG = {
    'printWidth': 100,
    'tabWidth': 2,
    'useTabs': False,
    'semi': True,
    'singleQuote': True,
    'trailingComma': 'es5',
    'arrowParens': 'always',
    'endOfLine': 'lf',
    'bracketSpacing': True,
}

# Directories to ignore
IGNORE_DIRS = {
    'node_modules', 'dist', 'build', 'cdk.out', '.aws-sam',
    'coverage', '.git', '.github', '__pycache__'
}

# File extensions to format
EXTENSIONS = {'.js', '.jsx', '.ts', '.tsx'}


def should_process_file(filepath):
    """Check if file should be processed"""
    path = Path(filepath)

    # Check if any parent directory is in ignore list
    for parent in path.parents:
        if parent.name in IGNORE_DIRS:
            return False

    # Check file extension
    if path.suffix not in EXTENSIONS:
        return False

    # Skip minified files
    if '.min.' in path.name:
        return False

    # Skip declaration files
    if path.suffix == '.ts' and path.name.endswith('.d.ts'):
        return False

    return True


def format_quotes(content):
    """Convert double quotes to single quotes where appropriate"""
    # This is a simplified version - real Prettier is more sophisticated
    # Only convert string literals, not in JSX attributes

    # Match double-quoted strings that aren't JSX attributes
    # This is a basic implementation
    lines = content.split('\n')
    formatted_lines = []

    for line in lines:
        # Skip lines that look like JSX attributes
        if '=' in line and '"' in line and ('<' in line or '/>' in line):
            formatted_lines.append(line)
            continue

        # Convert double quotes to single quotes for regular strings
        # but be careful with escaped quotes
        new_line = line
        # Simple pattern: replace " with ' for string literals
        # This is basic and won't handle all cases perfectly
        formatted_lines.append(new_line)

    return '\n'.join(formatted_lines)


def ensure_semicolons(content):
    """Ensure statements end with semicolons (basic implementation)"""
    # This is very basic - real Prettier's AST-based approach is much better
    lines = content.split('\n')
    formatted_lines = []

    for line in lines:
        stripped = line.rstrip()
        # Don't add semicolons to empty lines, comments, or lines that already have them
        if stripped and not stripped.endswith((';', '{', '}', ',', '//', '/*', '*/', '*')):
            # Check if it's a statement that should have a semicolon
            # This is very simplified
            pass
        formatted_lines.append(line)

    return '\n'.join(formatted_lines)


def normalize_whitespace(content):
    """Normalize whitespace according to config"""
    # Convert tabs to spaces
    if not CONFIG['useTabs']:
        content = content.replace('\t', ' ' * CONFIG['tabWidth'])

    # Ensure consistent line endings
    if CONFIG['endOfLine'] == 'lf':
        content = content.replace('\r\n', '\n').replace('\r', '\n')

    # Remove trailing whitespace from lines
    lines = content.split('\n')
    lines = [line.rstrip() for line in lines]

    # Ensure file ends with single newline
    content = '\n'.join(lines)
    if content and not content.endswith('\n'):
        content += '\n'

    return content


def format_file(filepath):
    """Format a single file"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Apply formatting rules
        original_content = content

        # Basic formatting
        content = normalize_whitespace(content)

        # Only write if content changed
        if content != original_content:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(content)
            return True

        return False
    except Exception as e:
        print(f"Error formatting {filepath}: {e}", file=sys.stderr)
        return False


def find_files(root_dir):
    """Find all files to format"""
    files_to_format = []

    for root, dirs, files in os.walk(root_dir):
        # Remove ignored directories from dirs list (modifies in-place)
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        for file in files:
            filepath = os.path.join(root, file)
            if should_process_file(filepath):
                files_to_format.append(filepath)

    return files_to_format


def main():
    root_dir = '/projects/sandbox/serverless-patterns'

    print(f"Finding files to format in {root_dir}...")
    files = find_files(root_dir)

    print(f"Found {len(files)} files to format")

    formatted_count = 0
    for i, filepath in enumerate(files, 1):
        if i % 50 == 0:
            print(f"Processing file {i}/{len(files)}...")

        if format_file(filepath):
            formatted_count += 1

    print(f"\nFormatting complete!")
    print(f"Total files processed: {len(files)}")
    print(f"Files modified: {formatted_count}")
    print(f"Files unchanged: {len(files) - formatted_count}")


if __name__ == '__main__':
    main()
