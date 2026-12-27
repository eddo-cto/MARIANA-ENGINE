import unittest
from mariana import soglie, grounding, adjudication_guard
class T(unittest.TestCase):
    def test_valori_allineati_al_codice(self):
        self.assertEqual(soglie.SOGLIE["_MIN_QUOTE_CHARS"]["valore"], grounding._MIN_QUOTE_CHARS)
        self.assertEqual(soglie.SOGLIE["_MIN_CONTEXT_CHARS"]["valore"], grounding._MIN_CONTEXT_CHARS)
    def test_stati_validi(self):
        for k,v in soglie.SOGLIE.items(): self.assertIn(v["stato"],{"TARATA","TARATA_CON_LIMITI","NON_TARATA","SOLO_REGISTRO","FUORI_PERCORSO","POLITICA","INERTE","REGOLA_ESPLICITA"},k)
    def test_permutazione_registro(self):
        r,p=adjudication_guard.length_bias_permutation([1,2,3,4,5,6,7,8],[0,0,0,0,1,1,1,1],n_perm=500)
        self.assertGreater(r,0.8); self.assertLess(p,0.05)
if __name__=='__main__': unittest.main()


class Percorso(unittest.TestCase):
    def test_moduli_del_registro_esistono(self):
        import os
        from mariana import soglie
        d = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "mariana")
        for k, m in soglie.MODULO.items():
            self.assertTrue(os.path.exists(os.path.join(d, m + ".py")), (k, m))
        self.assertEqual(set(soglie.MODULO), set(soglie.SOGLIE))

    def test_dichiarazioni_solo_api_coerenti(self):
        from mariana import soglie
        from mariana.percorso import moduli_core
        core = moduli_core()
        for k, v in soglie.SOGLIE.items():
            if "solo API" in v["dove"]:
                self.assertFalse(soglie.nel_percorso(k, core), k)

    def test_flag_nel_registro(self):
        from tests.test_vocabolario_rigido import payload
        from mariana.pipeline import discipline
        L = discipline(payload()).ledger
        f = [x for x in L.flags if x.startswith("SOGLIE NON TARATE NEL PERCORSO")]
        self.assertEqual(len(f), 1)
        for nome in ("DEEP_CAUSAL_MIN_FINDINGS", "_ALL_HELD_MIN"):
            self.assertIn(nome, f[0])
        for nome in ("length_bias_threshold", "weak_threshold_supporto", "criterio_condanna"):
            self.assertNotIn(nome, f[0])
