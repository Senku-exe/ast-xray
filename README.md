# ast-xray

[![CI](https://github.com/Senku-exe/ast-xray/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/ast-xray/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Pure-stdlib Python AST analyzer for cyclomatic complexity, nesting depth, mutable defaults, and Tarjan import cycles.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Computes per-function McCabe cyclomatic complexity and maximum control-flow nesting depth.
- Detects classic Python mutable default argument bugs (`def f(x=[]):`).
- Builds local import graphs and finds exact strongly connected circular import cycles via Tarjan's algorithm.
- Supports JSON reports and CI complexity gating (`--max-complexity`).

## Quick Start

```bash
git clone https://github.com/Senku-exe/ast-xray.git
cd ast-xray
PYTHONPATH=src python -m ast_xray --help
```

### Example

```bash
PYTHONPATH=src python -m ast_xray scan src --max-complexity 10
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
