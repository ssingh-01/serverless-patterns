# ESLint and Prettier Quick Reference Guide

## Quick Start

### Install Dependencies

```bash
# At repository root
npm install

# For individual projects
cd <project-directory>
npm install
```

## Available Commands

### Linting (ESLint)

```bash
# Check for linting issues
npm run lint

# Automatically fix linting issues
npm run lint:fix
```

### Formatting (Prettier)

```bash
# Format all files
npm run format

# Check if files are formatted (without modifying)
npm run format:check
```

## Configuration Files

- **`.eslintrc.json`** - ESLint rules and configuration
- **`.prettierrc.json`** - Prettier formatting rules
- **`.prettierignore`** - Files to exclude from formatting

## Key Style Rules

- **Quotes**: Single quotes (`'`) for strings
- **Semicolons**: Required at end of statements
- **Indentation**: 2 spaces (no tabs)
- **Line Length**: 100 characters maximum
- **Line Endings**: LF (Unix-style)
- **Trailing Commas**: ES5-compatible (objects, arrays)
- **Arrow Functions**: Always use parentheses around parameters

## Supported File Types

- JavaScript (`.js`)
- JavaScript with JSX (`.jsx`)
- TypeScript (`.ts`)
- TypeScript with JSX (`.tsx`)

## IDE Setup

### VS Code

1. Install extensions:
   - ESLint: `dbaeumer.vscode-eslint`
   - Prettier: `esbenp.prettier-vscode`

2. Add to `.vscode/settings.json`:
   ```json
   {
     "editor.formatOnSave": true,
     "editor.defaultFormatter": "esbenp.prettier-vscode",
     "editor.codeActionsOnSave": {
       "source.fixAll.eslint": true
     }
   }
   ```

### WebStorm / IntelliJ IDEA

1. Go to Settings → Languages & Frameworks → JavaScript → Code Quality Tools
2. Enable ESLint and configure automatic ESLint configuration
3. Go to Settings → Languages & Frameworks → JavaScript → Prettier
4. Enable Prettier and set to run on save

## Common Issues

### Files Not Formatting

- Check if file is in `.prettierignore`
- Ensure file extension is `.js`, `.jsx`, `.ts`, or `.tsx`
- Verify Prettier is installed: `npm list prettier`

### ESLint Errors

- Run `npm run lint:fix` to auto-fix many issues
- Check `.eslintrc.json` for specific rules
- Some rules require manual fixes

### Installation Issues

- Delete `node_modules` and `package-lock.json`
- Run `npm install` again
- Check Node.js version (recommended: Node 16+)

## CI/CD Integration

Add to your pipeline:

```yaml
# Example for GitHub Actions
- name: Install Dependencies
  run: npm ci

- name: Run ESLint
  run: npm run lint

- name: Check Prettier Formatting
  run: npm run format:check
```

## Pre-commit Hooks (Optional)

To automatically lint and format before committing:

```bash
npm install --save-dev husky lint-staged
npx husky install
npx husky add .husky/pre-commit "npx lint-staged"
```

Add to `package.json`:
```json
{
  "lint-staged": {
    "*.{js,jsx,ts,tsx}": [
      "eslint --fix",
      "prettier --write"
    ]
  }
}
```

## Resources

- [ESLint Documentation](https://eslint.org/docs/latest/)
- [Prettier Documentation](https://prettier.io/docs/en/)
- [TypeScript ESLint](https://typescript-eslint.io/)
- [React ESLint Plugin](https://github.com/jsx-eslint/eslint-plugin-react)

## Support

For detailed documentation, see:
- `.agents/ESLINT_PRETTIER_SETUP.md` - Complete setup guide
- `.agents/TASK_COMPLETED.txt` - Implementation details

---

**Note**: All 246 projects in this repository have been configured with ESLint and Prettier. Each project extends the root configuration for consistency.
