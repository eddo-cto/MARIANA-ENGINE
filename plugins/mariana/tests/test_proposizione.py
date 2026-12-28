import unittest
from mariana import proposizione as P


def pr(**k):
    base = {"tipo": "calcolo", "oggetto": "incidenza interessi su entrate correnti", "valore_affermato": "98,59%",
            "luoghi": ["p.17"]}
    base.update(k)
    return P.valida(base)


class TestProposizione(unittest.TestCase):
    def test_valida_rifiuta_tipo_ignoto_e_campi_ignoti(self):
        with self.assertRaises(P.ProposizioneNonValida):
            P.valida({"tipo": "boh", "oggetto": "x"})
        with self.assertRaises(P.ProposizioneNonValida):
            P.valida({"tipo": "calcolo", "oggetto": "x", "verdetto": "difetto"})

    def test_numeri_italiani(self):
        self.assertEqual(P.numero("€ 191.117,09"), 191117.09)
        self.assertEqual(P.numero("98,59%"), 98.59)
        self.assertEqual(P.numero("1.200"), 1200.0)
        self.assertEqual(P.numero(" 413 "), 413.0)
        self.assertIsNone(P.numero("sono/non sono"))

    def test_stessa_con_valore(self):
        a = pr()
        b = pr(oggetto="percentuale di incidenza degli interessi passivi sulle entrate", luoghi=["17", "18"])
        ok, _ = P.stessa(a, b)
        self.assertTrue(ok)

    def test_valore_diverso_non_e_la_stessa(self):
        self.assertFalse(P.stessa(pr(), pr(valore_affermato="0,99%"))[0])

    def test_tipo_o_pagina_diversi(self):
        self.assertFalse(P.stessa(pr(), pr(tipo="presenza"))[0])   # v2: calcolo e coerenza sono la stessa famiglia
        self.assertFalse(P.stessa(pr(), pr(luoghi=["p.3"]))[0])

    def test_senza_valore_serve_oggetto_quasi_uguale(self):
        a = pr(valore_affermato=None, tipo="presenza", oggetto="esito verifica aggiornamento inventari")
        b = pr(valore_affermato=None, tipo="presenza", oggetto="verifica aggiornamento degli inventari esito")
        c = pr(valore_affermato=None, tipo="presenza", oggetto="asseverazione partecipate")
        self.assertTrue(P.stessa(a, b)[0])
        self.assertFalse(P.stessa(a, c)[0])

    def test_chiave_stabile(self):
        self.assertEqual(P.chiave(pr()), P.chiave(pr(luoghi=["99"])))


if __name__ == "__main__":
    unittest.main()


class TestD4NeiGruppi(unittest.TestCase):
    def _f(self, id_, ruolo, prop, citazione):
        from mariana.orchestrator import parse_finding
        raw = {"id": id_, "element": "x", "taxonomy_cell": "outputs", "defect_class": "numerical_local", "posta": "medium",
               "accusation": {"text": "t", "evidence": citazione}, "proposizione": prop}
        return parse_finding(raw, role_key=ruolo)

    def test_d4_fonde_citazioni_diverse_stessa_proposizione(self):
        from mariana.attestazione_ruoli import gruppi_duplicati
        src = "Tabella A riga uno con incidenza 98,59% ... Tabella B riga due con limite del 10% e altro testo lungo"
        p = {"tipo": "calcolo", "oggetto": "incidenza interessi entrate", "valore_affermato": "98,59%", "luoghi": ["17"]}
        a = self._f("vE1", "verifier", p, "Tabella A riga uno con incidenza 98,59%")
        b = self._f("pR1", "propagator", dict(p, oggetto="incidenza degli interessi sulle entrate correnti"),
                    "Tabella B riga due con limite del 10%")
        self.assertEqual([[x.id for x in g] for g in gruppi_duplicati([a, b], src)], [["vE1", "pR1"]])

    def test_stesso_ruolo_non_si_fonde_e_malformata_annotata(self):
        from mariana.attestazione_ruoli import gruppi_duplicati
        p = {"tipo": "calcolo", "oggetto": "incidenza interessi", "valore_affermato": "98,59%", "luoghi": ["17"]}
        a = self._f("vE1", "verifier", p, "citazione uno abbastanza lunga da contare")
        b = self._f("vE2", "verifier", p, "citazione due abbastanza lunga da contare")
        self.assertEqual(gruppi_duplicati([a, b], ""), [])
        c = self._f("vE3", "verifier", {"tipo": "boh", "oggetto": "x"}, "q")
        self.assertIsNone(c.proposizione)
        self.assertIn("proposizione scartata", c.declared_limit)


class TestV2(unittest.TestCase):
    def test_famiglia_numerica_e_confini_di_frase(self):
        a = P.valida({"tipo": "calcolo", "oggetto": "numero variazioni di bilancio", "valore_affermato": "n. 1", "luoghi": ["4"]})
        b = P.valida({"tipo": "coerenza", "oggetto": "variazioni di bilancio totali", "valore_affermato": "n. 1", "luoghi": ["4"]})
        self.assertTrue(P.stessa(a, b)[0])
        c = P.valida({"tipo": "presenza", "oggetto": "aggiornamento inventari", "valore_affermato": "sono/non sono aggiornati", "luoghi": ["9"]})
        d = P.valida({"tipo": "presenza", "oggetto": "inventari aggiornati", "valore_affermato": "gli inventari sono/non sono aggiornati", "luoghi": ["9"]})
        self.assertTrue(P.stessa(c, d)[0])

    def test_contenimento_richiede_frase_non_banale(self):
        self.assertFalse(P.valori_uguali(("t", "n."), ("t", "n. 1 variazioni")))

    def test_altri_valori_lista(self):
        with self.assertRaises(P.ProposizioneNonValida):
            P.valida({"tipo": "calcolo", "oggetto": "x", "altri_valori": "3"})
