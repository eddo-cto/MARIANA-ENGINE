"""Grafo degli import relativi del pacchetto a partire da pipeline: i moduli che possono agire sui verdetti."""
from __future__ import annotations
import ast, os
from functools import lru_cache

_DIR = os.path.dirname(os.path.abspath(__file__))


@lru_cache(maxsize=None)
def moduli_core(radice: str = "pipeline") -> frozenset:
    seen, stack = set(), [radice]
    while stack:
        m = stack.pop()
        if m in seen:
            continue
        seen.add(m)
        p = os.path.join(_DIR, m + ".py")
        if not os.path.exists(p):
            continue
        with open(p, encoding="utf-8") as fh:
            tree = ast.parse(fh.read())
        for n in ast.walk(tree):
            if isinstance(n, ast.ImportFrom) and n.level == 1:
                stack += [n.module.split(".")[0]] if n.module else [a.name for a in n.names]
    return frozenset(seen)
