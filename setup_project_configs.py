#!/usr/bin/env python3
"""
Script to create individual pyproject.toml files for Python projects that need them.
Projects with requirements.txt or setup.py are considered Python projects.
"""

import shutil
from pathlib import Path


def find_python_projects(root_dir: Path):
    """Find directories that contain Python projects."""
    python_projects = set()

    # Find directories with requirements.txt or setup.py
    for req_file in root_dir.rglob("requirements.txt"):
        python_projects.add(req_file.parent)

    for setup_file in root_dir.rglob("setup.py"):
        python_projects.add(setup_file.parent)

    # Exclude the root directory itself
    python_projects.discard(root_dir)

    return sorted(python_projects)


def has_pyproject_toml(project_dir: Path) -> bool:
    """Check if a project already has a pyproject.toml file."""
    return (project_dir / "pyproject.toml").exists()


def create_pyproject_toml(project_dir: Path, root_config: Path):
    """
    Create a pyproject.toml that references or inherits from the root configuration.
    For simplicity, we'll copy the root config to maintain independence.
    """
    dest = project_dir / "pyproject.toml"

    # Check if it already exists
    if dest.exists():
        return False

    # Copy the root configuration
    try:
        shutil.copy2(root_config, dest)
        return True
    except Exception as e:
        print(f"Error creating {dest}: {e}")
        return False


def main():
    """Main function to setup project configurations."""
    repo_root = Path(__file__).parent
    root_config = repo_root / "pyproject.toml"

    if not root_config.exists():
        print("Error: Root pyproject.toml not found!")
        return 1

    print(f"Scanning for Python projects in: {repo_root}")
    print("=" * 80)

    python_projects = find_python_projects(repo_root)

    if not python_projects:
        print("No Python projects found (projects with requirements.txt or setup.py).")
        return 0

    print(f"Found {len(python_projects)} Python projects")
    print("-" * 80)

    created_count = 0
    existing_count = 0

    for project_dir in python_projects:
        rel_path = project_dir.relative_to(repo_root)

        if has_pyproject_toml(project_dir):
            existing_count += 1
            print(f"  ⊙ {rel_path} (already has pyproject.toml)")
        else:
            if create_pyproject_toml(project_dir, root_config):
                created_count += 1
                print(f"  ✓ {rel_path} (created pyproject.toml)")

    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total Python projects: {len(python_projects)}")
    print(f"Created configurations: {created_count}")
    print(f"Already configured: {existing_count}")

    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
