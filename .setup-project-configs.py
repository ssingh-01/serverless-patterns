#!/usr/bin/env python3
"""
Setup ESLint and Prettier configurations for each project directory
"""

from pathlib import Path
import json
import os

# Root directory
ROOT_DIR = Path('/projects/sandbox/serverless-patterns')

# ESLint configuration
ESLINT_CONFIG = {
    "extends": ["../../.eslintrc.json"]
}

# Prettier configuration (reference to root)
PRETTIER_CONFIG = "../../.prettierrc.json"


def find_package_json_dirs():
    """Find all directories containing package.json files"""
    dirs = set()

    for root, _, files in os.walk(ROOT_DIR):
        if 'node_modules' in root or '.aws-sam' in root or 'cdk.out' in root:
            continue

        if 'package.json' in files:
            dirs.add(Path(root))

    return sorted(dirs)


def has_js_ts_files(directory):
    """Check if directory or subdirectories have JS/TS files"""
    for root, dirs, files in os.walk(directory):
        # Remove ignored directories
        dirs[:] = [d for d in dirs if d not in {'node_modules', '.aws-sam', 'cdk.out', 'dist', 'build'}]

        for file in files:
            if file.endswith(('.js', '.jsx', '.ts', '.tsx')) and not file.endswith('.d.ts'):
                return True

    return False


def setup_project_config(project_dir):
    """Setup ESLint and Prettier configs for a project"""
    # Only setup if there are JS/TS files
    if not has_js_ts_files(project_dir):
        return False

    # Calculate relative path to root configs
    try:
        rel_path = os.path.relpath(ROOT_DIR, project_dir)
        eslint_config = {
            "extends": [f"{rel_path}/.eslintrc.json"]
        }
        prettier_ref = f"{rel_path}/.prettierrc.json"
    except ValueError:
        # Can't calculate relative path
        return False

    # Create .eslintrc.json if it doesn't exist
    eslint_path = project_dir / '.eslintrc.json'
    if not eslint_path.exists():
        with open(eslint_path, 'w', encoding='utf-8') as f:
            json.dump(eslint_config, f, indent=2)
            f.write('\n')

    # Create .prettierrc (just reference to root)
    prettier_path = project_dir / '.prettierrc'
    if not prettier_path.exists():
        with open(prettier_path, 'w', encoding='utf-8') as f:
            f.write(f'"{prettier_ref}"\n')

    return True


def update_package_json(project_dir):
    """Update package.json to add lint and format scripts"""
    package_json_path = project_dir / 'package.json'

    try:
        with open(package_json_path, 'r', encoding='utf-8') as f:
            package_data = json.load(f)

        # Add scripts if they don't exist
        if 'scripts' not in package_data:
            package_data['scripts'] = {}

        scripts = package_data['scripts']

        # Add lint and format scripts if not present
        if 'lint' not in scripts:
            scripts['lint'] = 'eslint --ext .js,.jsx,.ts,.tsx .'

        if 'lint:fix' not in scripts:
            scripts['lint:fix'] = 'eslint --ext .js,.jsx,.ts,.tsx . --fix'

        if 'format' not in scripts:
            scripts['format'] = 'prettier --write "**/*.{js,jsx,ts,tsx}"'

        if 'format:check' not in scripts:
            scripts['format:check'] = 'prettier --check "**/*.{js,jsx,ts,tsx}"'

        # Write back
        with open(package_json_path, 'w', encoding='utf-8') as f:
            json.dump(package_data, f, indent=2)
            f.write('\n')

        return True
    except Exception as e:
        print(f"Error updating {package_json_path}: {e}")
        return False


def main():
    print("Finding project directories with package.json...")
    project_dirs = find_package_json_dirs()

    # Skip root directory
    project_dirs = [d for d in project_dirs if d != ROOT_DIR]

    print(f"Found {len(project_dirs)} project directories")

    configured_count = 0
    updated_count = 0

    for project_dir in project_dirs:
        # Setup configs
        if setup_project_config(project_dir):
            configured_count += 1

        # Update package.json
        if update_package_json(project_dir):
            updated_count += 1

    print(f"\nConfiguration complete!")
    print(f"Projects with config files created: {configured_count}")
    print(f"Package.json files updated: {updated_count}")


if __name__ == '__main__':
    main()
