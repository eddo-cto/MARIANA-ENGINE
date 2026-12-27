"""Lotto 2E-f: negativi contabili tra parentesi, solo nelle celle di tabella."""
import unittest
from mariana.prove import verifica_strutturata as V, numeri_stretti as N

SRC = ("The ECB reports a loss of €7.9 billion.\n\n| | 2024 € millions | 2023 € millions | Change € millions |\n|---|---|---|---|\n"
       "| Net interest income/(expense) | (6,983) | (7,193) | 310 |\n")
Q = "| Net interest income/(expense) | (6,983) | (7,193) | 310 |"


class Test2Ef(unittest.TestCase):
    def test_cella_negativa(self):
        self.assertEqual(N(Q, "en"), [-6983.0, -7193.0, 310.0])

    def test_prosa_invariata(self):
        self.assertEqual(N("Article 127(6) of the Treaty and point (b)(v)", "en"), [127.0, 6.0])
        self.assertEqual(N("costs (1,448) in prose", "en"), [1448.0])

    def test_ricalcolo_vero_su_riga_contabile(self):
        ok, _ = V(dict(expression="-6983-(-7193)", result=210, contested_quote=Q, stated_value=310), SRC)
        self.assertTrue(ok)

    def test_riga_coerente_respinta(self):
        src, q = SRC.replace("| 310 |", "| 210 |"), Q.replace("| 310 |", "| 210 |")
        ok, _ = V(dict(expression="-6983-(-7193)", result=210, contested_quote=q, stated_value=210), src)
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
