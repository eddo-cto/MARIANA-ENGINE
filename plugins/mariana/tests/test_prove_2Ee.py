"""Lotto 2E-e: i numeri si leggono con la convenzione del documento (inglese solo se esclusiva)."""
import unittest
from mariana.prove import verifica_strutturata as V, convenzione_numeri as CN, numeri_stretti as N

EN = ("The ECB reports a loss of €7.9 billion. The loss of €7,886 million reported in 2023 before the transfer from risk "
      "provisions. In 2023 the full release of the provision for financial risks of €6,620 million reduced the loss for "
      "that year to €1,226 million.")
Q = ("The loss of €7,886 million reported in 2023 before the transfer from risk provisions. In 2023 the full release of "
     "the provision for financial risks of €6,620 million reduced the loss for that year to €1,226 million")


class Test2Ee(unittest.TestCase):
    def test_convenzione(self):
        self.assertEqual(CN(EN), "en")
        self.assertEqual(CN("Un utile di 1.234.567 euro e un margine del 4,1%."), "it")
        self.assertEqual(CN("Valori misti: 1.234.567 e 4.1"), "it")        # misto: resta la lettura storica
        self.assertEqual(N("€1,226 million", "en"), [1226.0])
        self.assertEqual(N("1,226", "it"), [1.226])

    def test_prova_vera_in_inglese(self):
        ok, _ = V(dict(expression="7886-6620", result=1266, contested_quote=Q, stated_value=1226), EN)
        self.assertTrue(ok)

    def test_coerente_in_inglese_respinta(self):
        src, q = EN.replace("1,226", "1,266"), Q.replace("1,226", "1,266")
        ok, _ = V(dict(expression="7886-6620", result=1266, contested_quote=q, stated_value=1266), src)
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
