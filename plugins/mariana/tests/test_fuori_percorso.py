"""Lotto 2A, V2-V4: criterio 80/40, peso di contraddizione, ammissione delle negazioni ed etichetta del revisore
sono fuori dal percorso dei verdetti. Se qualcuno li collega al core, questo test fallisce e la soglia va tarata."""
import ast, os, unittest
from unittest import mock

import mariana.criterion as CR, mariana.evidence_pairing as EP, mariana.negation_spectrometry as NS
from mariana.pipeline import discipline
from tests.test_vocabolario_rigido import payload

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUORI = {"criterion", "evidence_pairing"}


def _moduli_percorso():
    seen, stack = set(), ["pipeline"]
    while stack:
        m = stack.pop()
        if m in seen:
            continue
        seen.add(m)
        p = os.path.join(ROOT, "mariana", m + ".py")
        if not os.path.exists(p):
            continue
        for n in ast.walk(ast.parse(open(p, encoding="utf-8").read())):
            if isinstance(n, ast.ImportFrom) and n.level == 1:
                stack += [n.module.split(".")[0]] if n.module else [a.name for a in n.names]
    return seen


def _boom(*a, **k):
    raise AssertionError("chiamato dal percorso dei verdetti")


class FuoriPercorso(unittest.TestCase):
    def test_statico(self):
        self.assertFalse(FUORI & _moduli_percorso())

    def test_dinamico(self):
        base = discipline(payload()).ledger
        targets = [(CR, n) for n in dir(CR) if callable(getattr(CR, n)) and not n.startswith("_")
                   and getattr(getattr(CR, n), "__module__", "") == CR.__name__]
        targets += [(EP, "pair_claim_with_evidence"), (EP, "build_local_prompt_context"), (NS, "admit")]
        with mock.patch.multiple("mariana.meta_epistemic.MetaGovernor", falsification_type1=_boom):
            patches = [mock.patch.object(mod, name, _boom) for mod, name in targets]
            for p in patches:
                p.start()
            try:
                L = discipline(payload()).ledger
            finally:
                for p in patches:
                    p.stop()
        self.assertEqual([f.verdict for f in base.findings], [f.verdict for f in L.findings])
        self.assertEqual(base.completion_state, L.completion_state)


if __name__ == "__main__":
    unittest.main()
