from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import scan_dir

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="ast-xray", description="Python AST complexity & cycle analyzer.")
    sub = p.add_subparsers(dest="cmd", required=True)
    sc = sub.add_parser("scan")
    sc.add_argument("path")
    sc.add_argument("--max-complexity", type=int, default=15)
    sc.add_argument("--json", action="store_true")
    args = p.parse_args(argv)
    res = scan_dir(Path(args.path))
    high = [f for rep in res["files"] for f in rep["functions"] if f["complexity"] > args.max_complexity]
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Files: {len(res['files'])} | Over-complex (>{args.max_complexity}): {len(high)} | Import cycles: {len(res['import_cycles'])}")
        for f in high:
            print(f"  [COMPLEX] {f['name']} (L{f['line']}) CC={f['complexity']} nest={f['max_nesting']}")
    return 1 if high or res["import_cycles"] else 0
