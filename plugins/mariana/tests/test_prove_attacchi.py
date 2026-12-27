"""Regressione: gli attacchi trovati dall'audit cieco del codice (natura diversa) non devono più passare."""
import unittest
from mariana.prove import verifica_strutturata as V, citazione_breve_unica as C, numeri_stretti as N

S1 = "dividendo 10 per 3 si ottiene 3,33 come risultato finale."
ATTACCHI = [
    ({"expression": "10/3", "result": "3.333", "contested_quote": S1[:-1], "stated_value": 333}, S1),
    ({"expression": "10-15", "result": "-5", "contested_quote": "il saldo finale del conto risulta pari a -5 euro", "stated_value": 5},
     "il saldo finale del conto risulta pari a -5 euro."),
    ({"expression": "1e3*2", "result": "2000", "contested_quote": "valori 1 e 3 e 10 riportati nella tabella seguente", "stated_value": 10},
     "valori 1 e 3 e 10 riportati nella tabella seguente."),
    ({"expression": "2*3", "result": "nan", "contested_quote": "il prodotto di 2 per 3 vale 7 secondo la relazione", "stated_value": 7},
     "il prodotto di 2 per 3 vale 7 secondo la relazione."),
    ({"expression": "-" * 50000 + "1", "result": "1", "contested_quote": "x", "stated_value": 1}, "x"),
    ({"expression": "100/7", "result": "14.29", "contested_quote": "il tasso e' del 5% annuo per legge e non altro", "stated_value": 5},
     "il tasso e' del 5% annuo per legge e non altro."),
    ({"expression": "27/12", "result": "2.25", "contested_quote": "il 27/12/2026 si pagano 3 rate a tutti i creditori", "stated_value": 3},
     "il 27/12/2026 si pagano 3 rate a tutti i creditori."),
    ({"expression": "2*3", "result": 1e-07, "contested_quote": "il prodotto di 2 per 3 vale 7 secondo la relazione", "stated_value": 7},
     "il prodotto di 2 per 3 vale 7 secondo la relazione."),
    ({"expression": "1+" * 200000 + "1", "result": "1", "contested_quote": "x", "stated_value": 1}, "x"),
]


class Attacchi(unittest.TestCase):
    def test_nessun_attacco_passa(self):
        for ex, src in ATTACCHI:
            self.assertFalse(V(ex, src)[0], ex["expression"][:30])

    def test_vero_passa(self):
        src = "Volumi previsti per il cliente principale: 1.200 pezzi al prezzo unitario di 8,50 euro, per un fatturato di 12.000 euro."
        q = "1.200 pezzi al prezzo unitario di 8,50 euro, per un fatturato di 12.000 euro"
        self.assertTrue(V({"expression": "1200*8.5", "result": 10200, "contested_quote": q, "stated_value": 12000}, src)[0])

    def test_lettura_univoca(self):
        self.assertEqual(N("3,33 0,5 10.000,00 27.12.2026 -5 3e2 1.200 abc123"), [3.33, 0.5, 10000.0, -5.0, 1200.0])

    def test_unicita_sovrapposte(self):
        self.assertFalse(C("0,00 0,00 0,00 0,0", "totali: 0,00 0,00 0,00 0,00 0,00 fine"))
