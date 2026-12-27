"""Lotto 2B, parte D: le due proprietà deterministiche devono restare vere; se cambiano, la soglia va ritarata."""
import itertools, unittest
from mariana import grounding as G
from mariana.meta_epistemic import MetaGovernor
from mariana.schema import IndependenceLevel


class D1Dominanza(unittest.TestCase):
    def test_contesto_dominato_dalla_citazione(self):
        # negation_context_risk è raggiunto dal core solo con citazioni gia' >= _MIN_QUOTE_CHARS
        self.assertLessEqual(G._MIN_CONTEXT_CHARS, min(G._MIN_QUOTE_CHARS, G._MIN_QUOTE_CHARS_UNICA))

    def test_nessuna_chiamata_sotto_la_soglia(self):
        seen = []
        orig = G.negation_context_risk
        G.negation_context_risk = lambda q, s: (seen.append(len(G.normalize(q))), orig(q, s))[1]
        try:
            src = "Il calcolo non e' nel prospetto. La norma di riferimento e' citata in modo esplicito qui."
            for a in range(0, len(src) - 5, 3):
                for b in range(a + 5, len(src), 7):
                    G.classify(src[a:b], src)
                    G.classify('"' + src[a:b] + '"', src)
        finally:
            G.negation_context_risk = orig
        self.assertTrue(seen)
        self.assertGreaterEqual(min(seen), min(G._MIN_QUOTE_CHARS, G._MIN_QUOTE_CHARS_UNICA))


class D2Coerenza(unittest.TestCase):
    def test_regola_equivalente(self):
        gov = MetaGovernor.__new__(MetaGovernor)
        for lvl in IndependenceLevel:
            for clean, noexp, nolim, cov in itertools.product([0, 1], repeat=4):
                _, sc = gov._structural_checks(
                    total_findings=5, holds=5 if clean else 3, defective=0 if clean else 1,
                    needs_expert=0 if noexp else 1, declared_limits=0 if nolim else 1,
                    coverage_flags=1 if cov else 0, independence=lvl, false_positives=0)
                scatta = sc >= 0.6
                if int(lvl) == 1:
                    continue   # a livello 1 il verdetto e' gia' NOT_INTERNALLY_VERIFIABLE senza soglia
                self.assertEqual(scatta, bool(clean and noexp and nolim and cov), (lvl, clean, noexp, nolim, cov))


if __name__ == "__main__":
    unittest.main()
