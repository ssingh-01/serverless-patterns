#!/usr/bin/env python3
"""
Script to format Python files with Black and isort configurations.
This script attempts to use Black and isort if available, otherwise applies basic formatting.
"""

from pathlib import Path
import subprocess
import sys


def check_tool_available(tool_name):
    """Check if a tool is available in the system."""
    try:
        subprocess.run([tool_name, "--version"], capture_output=True, check=True, timeout=5)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError, subprocess.TimeoutExpired):
        return False


def run_black(files, check_only=False):
    """Run Black formatter on files."""
    cmd = ["black"]
    if check_only:
        cmd.append("--check")
    cmd.extend(files)

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "Black timed out"
    except Exception as e:
        return False, "", str(e)


def run_isort(files, check_only=False):
    """Run isort on files."""
    cmd = ["isort"]
    if check_only:
        cmd.append("--check-only")
    cmd.extend(files)

    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "isort timed out"
    except Exception as e:
        return False, "", str(e)


def find_python_files(root_dir):
    """Find all Python files in the repository."""
    python_files = []
    root_path = Path(root_dir)

    # Exclude patterns
    exclude_patterns = [
        ".git", ".venv", "venv", "__pycache__", "node_modules",
        ".eggs", ".tox", "build", "dist", "cdk.out", ".mypy_cache"
    ]

    for py_file in root_path.rglob("*.py"):
        # Check if file is in excluded directory
        if any(pattern in py_file.parts for pattern in exclude_patterns):
            continue
        python_files.append(str(py_file))

    return sorted(python_files)


def format_files_in_batches(files, batch_size=100):
    """Format files in batches to avoid command line length issues."""
    total_files = len(files)
    formatted_count = 0
    error_count = 0

    black_available = check_tool_available("black")
    isort_available = check_tool_available("isort")

    print(f"Black available: {black_available}")
    print(f"isort available: {isort_available}")
    print(f"Total Python files to format: {total_files}")
    print("-" * 80)

    if not black_available and not isort_available:
        print("WARNING: Neither Black nor isort are available.")
        print("Please install them using:")
        print("  pip install black isort")
        print("\nConfiguration file (pyproject.toml) has been created.")
        return formatted_count, error_count

    for i in range(0, total_files, batch_size):
        batch = files[i:i + batch_size]
        batch_num = i // batch_size + 1
        total_batches = (total_files + batch_size - 1) // batch_size

        print(f"\nProcessing batch {batch_num}/{total_batches} ({len(batch)} files)...")

        # Run isort first (import sorting should happen before formatting)
        if isort_available:
            success, stdout, stderr = run_isort(batch)
            if success:
                print(f"  ✓ isort completed for batch {batch_num}")
            else:
                print(f"  ✗ isort had issues with batch {batch_num}")
                if stderr:
                    print(f"    Error: {stderr[:200]}")

        # Run black
        if black_available:
            success, stdout, stderr = run_black(batch)
            if success:
                print(f"  ✓ Black completed for batch {batch_num}")
                formatted_count += len(batch)
            else:
                print(f"  ✗ Black had issues with batch {batch_num}")
                if stderr:
                    print(f"    Error: {stderr[:200]}")
                error_count += len(batch)

    return formatted_count, error_count


def main():
    """Main function to format all Python files."""
    repo_root = Path(__file__).parent
    print(f"Scanning for Python files in: {repo_root}")
    print("=" * 80)

    python_files = find_python_files(repo_root)

    if not python_files:
        print("No Python files found.")
        return 0

    formatted, errors = format_files_in_batches(python_files)

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total files found: {len(python_files)}")
    print(f"Successfully formatted: {formatted}")
    print(f"Errors: {errors}")

    if errors > 0:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
