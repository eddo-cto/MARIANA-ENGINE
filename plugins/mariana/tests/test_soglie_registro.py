import unittest
from mariana import soglie, grounding, adjudication_guard
class T(unittest.TestCase):
    def test_valori_allineati_al_codice(self):
        self.assertEqual(soglie.SOGLIE["_MIN_QUOTE_CHARS"]["valore"], grounding._MIN_QUOTE_CHARS)
        self.assertEqual(soglie.SOGLIE["_MIN_CONTEXT_CHARS"]["valore"], grounding._MIN_CONTEXT_CHARS)
    def test_stati_validi(self):
        for k,v in soglie.SOGLIE.items(): self.assertIn(v["stato"],{"TARATA","TARATA_CON_LIMITI","NON_TARATA","SOLO_REGISTRO","FUORI_PERCORSO","POLITICA"},k)
    def test_permutazione_registro(self):
        r,p=adjudication_guard.length_bias_permutation([1,2,3,4,5,6,7,8],[0,0,0,0,1,1,1,1],n_perm=500)
        self.assertGreater(r,0.8); self.assertLess(p,0.05)
if __name__=='__main__': unittest.main()
