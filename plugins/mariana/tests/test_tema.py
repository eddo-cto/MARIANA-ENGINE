"""Specchio di sintesi: il tema si mostra come letto nel documento solo se ancorato."""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana.tema import verifica  # noqa: E402

SRC = """## Manifesto delle fonti
| `rel` | rel.md | abcdef123456 | 100 | ok |
[pagina 01]
COMUNE DI ESEMPIO
[pagina 02]
Organo di revisione Verbale n. 3 del 02/04/2025
RELAZIONE SUL RENDICONTO 2024"""


class Tema(unittest.TestCase):
    def test_ancorato_con_pagina(self):
        r = verifica({"ente": {"valore": "Comune di Esempio", "citazione": "COMUNE DI ESEMPIO"},
                      "tipo_atto": {"valore": "Verbale dell'organo di revisione",
                                    "citazione": "Organo di revisione Verbale n. 3"}}, SRC)
        self.assertTrue(r["campi"]["ente"]["ancorato"]); self.assertEqual(r["campi"]["ente"]["pagina"], 1)
        self.assertTrue(r["campi"]["tipo_atto"]["ancorato"])   # le preposizioni non contano
        self.assertEqual(r["ancorati"], 2)

    def test_valore_non_nella_citazione(self):
        r = verifica({"autore": {"valore": "Revisore unico", "citazione": "Organo di revisione"}}, SRC)
        self.assertFalse(r["campi"]["autore"]["ancorato"]); self.assertIn("unico", r["campi"]["autore"]["nota"])

    def test_citazione_inventata(self):
        r = verifica({"periodo": {"valore": "2023", "citazione": "esercizio 2023"}}, SRC)
        self.assertFalse(r["campi"]["periodo"]["ancorato"])

    def test_senza_citazione_e_domanda(self):
        r = verifica({"oggetto": "relazione", "domanda": "è coerente?"}, SRC)
        self.assertFalse(r["campi"]["oggetto"]["ancorato"]); self.assertEqual(r["domanda"], "è coerente?")

    def test_documenti_dal_manifesto(self):
        d = verifica({}, SRC)["documenti"]
        self.assertEqual(d[0]["documento"], "rel.md"); self.assertEqual(d[0]["pagine"], 2)


if __name__ == "__main__":
    unittest.main()
