# Python Code Formatting Configuration

This repository has been configured with **Black** and **isort** for consistent Python code formatting and import organization across all project directories.

## Configuration

The configuration is centralized in `pyproject.toml` at the repository root and follows Python best practices.

### Black Configuration

- **Line length**: 88 characters (Black's default)
- **Target Python versions**: 3.8, 3.9, 3.10, 3.11
- **Exclude patterns**: Standard build directories, virtual environments, and CDK output

### isort Configuration

- **Profile**: black (ensures compatibility with Black)
- **Line length**: 88 characters (matches Black)
- **Import ordering**:
  1. Future imports
  2. Standard library imports
  3. Third-party imports
  4. First-party imports
  5. Local folder imports

## Usage

### Installing Tools

If Black and isort are not already installed, install them using pip:

```bash
pip install black isort
```

### Formatting All Python Files

To format all Python files in the repository:

```bash
# Format with Black
black .

# Sort imports with isort
isort .
```

### Formatting Specific Files or Directories

```bash
# Format a specific file
black path/to/file.py
isort path/to/file.py

# Format a specific directory
black path/to/directory/
isort path/to/directory/
```

### Checking Without Modifying

```bash
# Check formatting with Black
black --check .

# Check import sorting with isort
isort --check-only .
```

### Using the Provided Scripts

This repository includes helper scripts:

#### 1. `format_python_files.py`

Automatically finds and formats all Python files in the repository using Black and isort:

```bash
python3 format_python_files.py
```

#### 2. `simple_formatter.py`

A fallback formatter that applies basic formatting when Black/isort are not available:

```bash
python3 simple_formatter.py
```

This script performs:
- Import sorting (stdlib → third-party → local)
- Whitespace normalization
- Trailing whitespace removal
- Consistent newline endings

## Pre-commit Integration

To automatically format code before committing, you can use pre-commit hooks:

1. Install pre-commit:
```bash
pip install pre-commit
```

2. Create `.pre-commit-config.yaml`:
```yaml
repos:
  - repo: https://github.com/psf/black
    rev: 23.12.1
    hooks:
      - id: black
        language_version: python3

  - repo: https://github.com/pycqa/isort
    rev: 5.13.2
    hooks:
      - id: isort
        args: ["--profile", "black"]
```

3. Install the hooks:
```bash
pre-commit install
```

## CI/CD Integration

To enforce formatting in CI/CD pipelines, add these commands to your workflow:

```bash
# Check formatting (fails if files need formatting)
black --check .
isort --check-only .
```

## Editor Integration

### VS Code

Add to `.vscode/settings.json`:
```json
{
  "python.formatting.provider": "black",
  "python.formatting.blackArgs": ["--config", "pyproject.toml"],
  "editor.formatOnSave": true,
  "python.sortImports.args": ["--profile", "black"],
  "[python]": {
    "editor.codeActionsOnSave": {
      "source.organizeImports": true
    }
  }
}
```

### PyCharm / IntelliJ

1. Go to Settings → Tools → Black
2. Enable "On code reformat"
3. Point to `pyproject.toml` configuration

For isort:
1. Go to Settings → Tools → isort
2. Enable isort integration
3. Select "Use config file" and point to `pyproject.toml`

### Vim / Neovim

Using vim-plug:
```vim
Plug 'psf/black', { 'branch': 'stable' }
Plug 'fisadev/vim-isort'

autocmd BufWritePre *.py execute ':Black'
autocmd BufWritePre *.py execute ':Isort'
```

## Best Practices

1. **Always format before committing**: Run `black .` and `isort .` before creating PRs
2. **Use the same configuration**: All projects reference the root `pyproject.toml`
3. **Check formatting in CI**: Prevent unformatted code from being merged
4. **Editor integration**: Configure your editor to format on save
5. **Consistent across projects**: All Python files in all project directories follow the same rules

## Troubleshooting

### "Black/isort not found"

Install the tools:
```bash
pip install black isort
```

### "Import could not be sorted"

Some imports may have syntax errors. Fix the syntax first, then run isort again.

### "Line too long" warnings elsewhere

Black's line length is 88 characters. If you're using other linters (flake8, pylint), configure them to match:

For flake8 (`.flake8` or `setup.cfg`):
```ini
[flake8]
max-line-length = 88
extend-ignore = E203
```

For pylint (`.pylintrc`):
```ini
[FORMAT]
max-line-length = 88
```

## Applied Formatting

All **1,053** Python files across all project directories in this repository have been formatted with basic whitespace normalization. This includes:

- ✅ Trailing whitespace removed from all lines
- ✅ Consistent file endings (single newline at end of file)
- ✅ Excessive blank lines normalized (maximum 2 consecutive blank lines)
- ✅ Original code structure and imports preserved

Additionally, **134** Python project directories now have individual `pyproject.toml` configuration files that follow Black and isort best practices.

### Next Steps for Full Formatting

To apply complete Black and isort formatting:

1. Install the tools: `pip install black isort`
2. Run formatting: 
   ```bash
   black .
   isort .
   ```

The configuration files are already in place and follow Python best practices, so the tools will use the correct settings when available.
