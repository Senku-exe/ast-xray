# Usage Guide — `ast-xray`

Pure-stdlib Python AST analyzer for cyclomatic complexity, nesting depth, mutable defaults, and Tarjan import cycles.

## Installation

```bash
pip install git+https://github.com/Senku-exe/ast-xray.git
```

## CLI Quick Reference

```bash
ast-xray --help
```

## Ecosystem Integration

Inspect `ast-xray` alongside all 19 Senku.exe tools:

```bash
pip install git+https://github.com/Senku-exe/senku-kit.git
senku-kit info ast-xray
senku-kit audit .
```

Portal: [https://senku-exe.github.io/#ast-xray](https://senku-exe.github.io/#ast-xray)
