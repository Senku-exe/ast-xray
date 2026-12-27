from __future__ import annotations

import ast
from pathlib import Path
from typing import Dict, List, Set

def _cyclomatic(node: ast.AST) -> int:
    score = 1
    for child in ast.walk(node):
        if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.ExceptHandler, ast.IfExp, ast.With, ast.AsyncWith)):
            score += 1
        elif isinstance(child, ast.BoolOp):
            score += len(child.values) - 1
    return score

def _max_nesting(node: ast.AST, depth: int = 0) -> int:
    best = depth
    for child in ast.iter_child_nodes(node):
        if isinstance(child, (ast.If, ast.For, ast.AsyncFor, ast.While, ast.Try, ast.With, ast.AsyncWith)):
            best = max(best, _max_nesting(child, depth + 1))
        else:
            best = max(best, _max_nesting(child, depth))
    return best

def analyze_source(source: str, filename: str = "<string>") -> dict:
    tree = ast.parse(source, filename=filename)
    functions = []
    mutable_defaults = []
    imports: Set[str] = set()

    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            cc = _cyclomatic(node)
            nest = _max_nesting(node)
            functions.append({"name": node.name, "line": node.lineno, "complexity": cc, "max_nesting": nest})
            for d in node.args.defaults + node.args.kw_defaults:
                if isinstance(d, (ast.List, ast.Dict, ast.Set)):
                    mutable_defaults.append({"function": node.name, "line": node.lineno})
        elif isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module)
    return {
        "file": filename,
        "functions": sorted(functions, key=lambda f: f["complexity"], reverse=True),
        "mutable_defaults": mutable_defaults,
        "imports": sorted(imports),
    }

def find_cycles(graph: Dict[str, List[str]]) -> List[List[str]]:
    """Tarjan's algorithm returning non-trivial strongly connected components."""
    idx_counter = 0
    stack: List[str] = []
    on_stack: Set[str] = set()
    indices: Dict[str, int] = {}
    lowlink: Dict[str, int] = {}
    cycles: List[List[str]] = []

    def strongconnect(v: str) -> None:
        nonlocal idx_counter
        indices[v] = lowlink[v] = idx_counter
        idx_counter += 1
        stack.append(v); on_stack.add(v)
        for w in graph.get(v, []):
            if w not in indices:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif w in on_stack:
                lowlink[v] = min(lowlink[v], indices[w])
        if lowlink[v] == indices[v]:
            scc = []
            while True:
                w = stack.pop(); on_stack.remove(w)
                scc.append(w)
                if w == v:
                    break
            if len(scc) > 1:
                cycles.append(sorted(scc))

    for node in sorted(graph):
        if node not in indices:
            strongconnect(node)
    return cycles

def scan_dir(target: Path) -> dict:
    py_files = [target] if target.is_file() else sorted(target.rglob("*.py"))
    reports = []
    mod_map: Dict[str, Path] = {}
    for f in py_files:
        mod_map[f.stem] = f
    graph: Dict[str, List[str]] = {}
    for f in py_files:
        rep = analyze_source(f.read_text(encoding="utf-8"), str(f))
        reports.append(rep)
        local_deps = [imp.split(".")[-1] for imp in rep["imports"] if imp.split(".")[-1] in mod_map and imp.split(".")[-1] != f.stem]
        graph[f.stem] = sorted(set(local_deps))
    return {"files": reports, "import_cycles": find_cycles(graph)}
