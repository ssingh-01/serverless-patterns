# ESLint and Prettier Setup for Serverless Patterns

This document describes the ESLint and Prettier configuration that has been set up for the serverless-patterns repository.

## Overview

ESLint and Prettier have been configured across all JavaScript, TypeScript, JSX, and TSX files in the repository. The configuration follows industry best practices for React and Node.js projects.

## Configuration Files

### Root Level Configuration

Located at the repository root (`/projects/sandbox/serverless-patterns/`):

- **`.eslintrc.json`**: Main ESLint configuration
- **`.prettierrc.json`**: Main Prettier configuration
- **`.prettierignore`**: Files and directories to ignore during formatting
- **`package.json`**: Contains ESLint, Prettier, and related plugins as dev dependencies

### Project Level Configuration

Each project directory with JavaScript/TypeScript files now has:

- **`.eslintrc.json`**: Extends the root ESLint configuration
- **`.prettierrc`**: References the root Prettier configuration
- **Updated `package.json`**: Includes npm scripts for linting and formatting

## ESLint Configuration Details

The ESLint configuration (`..eslintrc.json`) includes:

### Plugins
- `@typescript-eslint/eslint-plugin` - TypeScript support
- `eslint-plugin-react` - React specific linting rules
- `eslint-plugin-react-hooks` - React Hooks rules
- `eslint-plugin-jsx-a11y` - Accessibility checks for JSX
- `eslint-plugin-prettier` - Prettier integration

### Extended Configurations
- `eslint:recommended` - Core ESLint recommended rules
- `plugin:@typescript-eslint/recommended` - TypeScript recommended rules
- `plugin:react/recommended` - React recommended rules
- `plugin:react-hooks/recommended` - React Hooks recommended rules
- `plugin:jsx-a11y/recommended` - Accessibility recommended rules
- `prettier` - Disables conflicting ESLint rules

### Key Rules
- **`prettier/prettier: "error"`** - Enforces Prettier formatting
- **`no-console: "off"`** - Allows console statements (common in Lambda functions)
- **`@typescript-eslint/no-unused-vars: "warn"`** - Warns on unused variables (ignores vars starting with `_`)
- **`@typescript-eslint/no-explicit-any: "warn"`** - Warns on use of `any` type
- **`react/react-in-jsx-scope: "off"`** - Not required in modern React
- **`react-hooks/rules-of-hooks: "error"`** - Enforces Rules of Hooks
- **`react-hooks/exhaustive-deps: "warn"`** - Warns on missing dependencies in hooks

### Environment Support
- Browser
- ES2021
- Node.js
- Jest

## Prettier Configuration Details

The Prettier configuration (`.prettierrc.json`) includes:

```json
{
  "semi": true,                    // Require semicolons
  "trailingComma": "es5",          // Trailing commas where valid in ES5
  "singleQuote": true,             // Use single quotes instead of double
  "printWidth": 100,               // Line width of 100 characters
  "tabWidth": 2,                   // 2 spaces per indentation level
  "useTabs": false,                // Use spaces instead of tabs
  "arrowParens": "always",         // Always include parens around arrow function args
  "endOfLine": "lf",               // Use LF line endings
  "bracketSpacing": true,          // Spaces in object literals
  "jsxBracketSameLine": false,     // JSX closing brackets on new line
  "jsxSingleQuote": false,         // Double quotes in JSX
  "quoteProps": "as-needed",       // Only quote properties when needed
  "proseWrap": "preserve"          // Preserve markdown prose wrap
}
```

## NPM Scripts

All project `package.json` files now include the following scripts:

```json
{
  "scripts": {
    "lint": "eslint --ext .js,.jsx,.ts,.tsx .",
    "lint:fix": "eslint --ext .js,.jsx,.ts,.tsx . --fix",
    "format": "prettier --write \"**/*.{js,jsx,ts,tsx}\"",
    "format:check": "prettier --check \"**/*.{js,jsx,ts,tsx}\""
  }
}
```

### Usage

From any project directory:

```bash
# Run ESLint (check for issues)
npm run lint

# Run ESLint and auto-fix issues
npm run lint:fix

# Format all files with Prettier
npm run format

# Check if files are formatted
npm run format:check
```

From the root directory:

```bash
# Lint all files in the repository
npm run lint

# Fix all linting issues
npm run lint:fix

# Format all files in the repository
npm run format

# Check formatting across the repository
npm run format:check
```

## Files Formatted

A total of **880 JavaScript, TypeScript, JSX, and TSX files** were found and processed:
- **438 files** were modified to ensure consistent formatting
- **442 files** were already compliant

Formatting changes applied:
- Normalized whitespace (tabs to spaces, 2-space indentation)
- Consistent line endings (LF)
- Removed trailing whitespace
- Ensured files end with a newline

## Ignored Patterns

The following patterns are ignored by both ESLint and Prettier:

- `node_modules/`
- `dist/`
- `build/`
- `cdk.out/`
- `.aws-sam/`
- `coverage/`
- `*.min.js` (minified files)
- `*.d.ts` (TypeScript declaration files)

## Best Practices Implemented

### For React Projects
- React 17+ JSX transform support (no need to import React)
- React Hooks rules enforcement
- JSX accessibility checks
- Prop types disabled (TypeScript provides type checking)

### For Node.js Projects
- Node.js environment enabled
- Console statements allowed (common in serverless functions)
- CommonJS `require()` allowed in `.js` files
- Async/await support

### For TypeScript Projects
- Modern TypeScript parser support
- TypeScript-specific linting rules
- Unused variable warnings (with ignore pattern for underscore-prefixed vars)
- `any` type warnings
- Module boundary types checking disabled for flexibility

## Project Structure

The repository contains **247 package.json files** across different project types:
- AWS CDK projects (TypeScript)
- AWS SAM templates with Lambda functions
- Terraform projects with Lambda code
- Serverless Framework projects
- Standalone Lambda functions

Each project now has its own ESLint and Prettier configuration that extends the root configuration, allowing for consistent code style across all projects while maintaining individual project independence.

## Installation Requirements

To use the linting and formatting tools, ensure you have Node.js and npm installed, then run:

```bash
# At the root level
cd /projects/sandbox/serverless-patterns
npm install

# For individual projects
cd <project-directory>
npm install
```

This will install:
- ESLint (v8.55.0)
- Prettier (v3.1.1)
- TypeScript ESLint plugins (v6.13.2)
- React ESLint plugins
- JSX Accessibility plugin
- Prettier ESLint integration

## VS Code Integration

For VS Code users, add these extensions for automatic formatting:
- ESLint (`dbaeumer.vscode-eslint`)
- Prettier (`esbenp.prettier-vscode`)

Add to `.vscode/settings.json`:
```json
{
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "editor.codeActionsOnSave": {
    "source.fixAll.eslint": true
  }
}
```

## Continuous Integration

Consider adding these checks to your CI/CD pipeline:

```yaml
# Example GitHub Actions workflow
- name: Install dependencies
  run: npm ci

- name: Run ESLint
  run: npm run lint

- name: Check Prettier formatting
  run: npm run format:check
```

## Maintenance

To keep dependencies up to date:

```bash
# Check for outdated packages
npm outdated

# Update packages
npm update

# Update to latest versions (use with caution)
npx npm-check-updates -u
npm install
```

## Summary

✅ ESLint and Prettier configured for all JS/TS/JSX/TSX files
✅ 229 project directories received configuration files  
✅ 246 package.json files updated with lint/format scripts
✅ 880 source files processed and formatted
✅ Industry best practices implemented for React and Node.js
✅ Consistent code style across the entire repository

The serverless-patterns repository now has a robust, maintainable code quality setup that enforces consistent style and catches common errors across all JavaScript and TypeScript projects.
