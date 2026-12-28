"""P3: prove eseguibili per tipo (coerenza, temporale, presenza)."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mariana.prove_tipo import esegui, enforce_prove_tipo  # noqa: E402

TESTO = ("[pagina 01]\nLa spesa corrente 2021 è di 300.175.891,63.\nIl risultato è stato / non è stato adeguato.\n"
         "Avanzo applicato dal 2019.\n[pagina 02]\nSpesa corrente 2021: 300.175.891,73. Approvato il 4 maggio 2023.\n")


class TestCoerenza(unittest.TestCase):
    def test_regge_due_valori_nelle_pagine(self):
        e, m = esegui({"tipo": "coerenza", "valore_affermato": "300.175.891,63",
                       "valore_atteso": "300.175.891,73", "luoghi": ["p.1", "p.2"],
                       "etichette": ["spesa corrente 2021", "Spesa corrente 2021"]}, TESTO)
        self.assertEqual(e, "regge")
        self.assertIn("300.175.891,63", m)

    def test_valori_uguali_incoerente(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "1.000,00", "valore_atteso": "1000"}, TESTO)
        self.assertEqual(e, "incoerente")

    def test_valore_calcolato_non_eseguibile(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "300.175.891,63",
                       "valore_atteso": "999.999,99"}, TESTO)
        self.assertEqual(e, "non_eseguibile")

    def test_pagina_sbagliata_non_eseguibile(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "300.175.891,73",
                       "valore_atteso": "300.175.891,63", "luoghi": ["p.2"]}, TESTO)
        self.assertEqual(e, "non_eseguibile")

    def test_unico_importo_in_frase(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "€ 300.175.891,63",
                       "valore_atteso": "riconciliato con 300.175.891,73",
                       "etichette": ["spesa corrente", "spesa corrente"]}, TESTO)
        self.assertEqual(e, "regge")

    def test_numeri_piccoli_esclusi(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "14 caratteri",
                       "valore_atteso": "15 caratteri"}, TESTO)
        self.assertEqual(e, "non_eseguibile")


class TestTemporaleEPresenza(unittest.TestCase):
    def test_anno_regge(self):
        e, _ = esegui({"tipo": "temporale", "valore_affermato": "2019", "valore_atteso": "2021"}, TESTO)
        self.assertEqual(e, "regge")

    def test_data_in_lettere_regge(self):
        e, _ = esegui({"tipo": "temporale", "valore_affermato": "04/05/2023", "valore_atteso": "30/04/2023"}, TESTO)
        self.assertEqual(e, "regge")

    def test_date_uguali_incoerente(self):
        e, _ = esegui({"tipo": "temporale", "valore_affermato": "2021", "valore_atteso": "2021"}, TESTO)
        self.assertEqual(e, "incoerente")

    def test_alternativa_non_sciolta(self):
        e, _ = esegui({"tipo": "presenza", "valore_affermato": "è stato / non è stato"}, TESTO)
        self.assertEqual(e, "regge")

    def test_assenza_generica_non_dimostrabile(self):
        e, _ = esegui({"tipo": "presenza", "valore_affermato": None, "valore_atteso": "importo"}, TESTO)
        self.assertEqual(e, "non_eseguibile")

    def test_tipo_senza_prova(self):
        self.assertIsNone(esegui({"tipo": "norma"}, TESTO))
        self.assertIsNone(esegui(None, TESTO))


class TestNelCore(unittest.TestCase):
    def _f(self, prop, verdict):
        from mariana.schema import Verdict
        class A:  # accusa minima
            evidence = ""
            execution = None
        class F:
            pass
        f = F()
        f.id, f.proposizione, f.accusation, f.declared_limit = "x1", prop, A(), ""
        f.authority_cited, f.verdict = None, getattr(Verdict, verdict)
        return f

    def test_incoerente_segnalata_senza_cambio_di_verdetto(self):
        from mariana.schema import Verdict
        f = self._f({"tipo": "coerenza", "valore_affermato": "5,00", "valore_atteso": "5"}, "ARTIFACT_DEFECTIVE")
        self.assertEqual(enforce_prove_tipo([f], TESTO), ["x1"])
        self.assertEqual(f.verdict, Verdict.ARTIFACT_DEFECTIVE)
        self.assertEqual(f.prova_tipo["esito"], "incoerente")

    def test_proposizione_parziale_non_eseguita(self):
        p = {"tipo": "temporale", "valore_affermato": "2019", "valore_atteso": "2021"}
        e, m = esegui(p, TESTO, "Il calo di 533.771,41 è attribuito alla gestione ordinaria; confronto col 2019.")
        self.assertEqual(e, "non_eseguibile")
        self.assertIn("533.771,41", m)

    def test_accusa_con_importi_nella_proposizione_eseguita(self):
        p = {"tipo": "coerenza", "valore_affermato": "300.175.891,63", "valore_atteso": "300.175.891,73",
             "etichette": ["spesa corrente", "spesa corrente"]}
        e, _ = esegui(p, TESTO, "Spesa 300.175.891,63 a p.1 contro 300.175.891,73 a p.2.")
        self.assertEqual(e, "regge")

    def test_regge_non_cambia_verdetto(self):
        from mariana.schema import Verdict
        f = self._f({"tipo": "temporale", "valore_affermato": "2019", "valore_atteso": "2021"}, "ARTIFACT_DEFECTIVE")
        self.assertEqual(enforce_prove_tipo([f], TESTO), [])
        self.assertEqual(f.verdict, Verdict.ARTIFACT_DEFECTIVE)
        self.assertEqual(f.prova_tipo["esito"], "regge")

    def test_norme_annotate_non_verificate(self):
        f = self._f({"tipo": "norma", "fonte_regola": "art. 239 d.lgs. n. 267/2000"}, "ARTIFACT_DEFECTIVE")
        enforce_prove_tipo([f], TESTO)
        self.assertEqual(f.prova_tipo["norme"][0]["stato"], "non_verificata")


if __name__ == "__main__":
    unittest.main()


class TestPresenzaCercaV2(unittest.TestCase):
    def test_nessun_termine_regge(self):
        e, m = esegui({"tipo": "presenza", "valore_affermato": None, "cerca": ["fondo contenzioso", "passività potenziali"]}, TESTO)
        self.assertEqual(e, "regge")

    def test_termine_presente_da_leggere(self):
        e, m = esegui({"tipo": "presenza", "valore_affermato": None, "cerca": ["spesa corrente"]}, TESTO)
        self.assertEqual(e, "non_eseguibile")
        self.assertIn("pagina 1", m)

    def test_termini_troppo_corti_ignorati(self):
        e, _ = esegui({"tipo": "presenza", "valore_affermato": None, "cerca": ["iva"]}, TESTO)
        self.assertEqual(e, "non_eseguibile")

    def test_valida_cerca(self):
        from mariana.proposizione import valida
        self.assertEqual(valida({"tipo": "presenza", "oggetto": "x", "cerca": ["a b", " "]})["cerca"], ["a b"])


class TestEtichetteV4(unittest.TestCase):
    T = ("[pagina 01]\nRecupero evasione IMU 60.630.729,89\n\n\n\n\nAltro testo\n"
         "Titolo I residui 26.835.686,23\n")

    def test_senza_etichette_non_eseguibile(self):
        e, m = esegui({"tipo": "coerenza", "valore_affermato": "60.630.729,89", "valore_atteso": "26.835.686,23"},
                      self.T)
        self.assertEqual(e, "non_eseguibile")
        self.assertIn("etichette mancanti", m)

    def test_importo_riferito_ad_altra_voce(self):
        e, m = esegui({"tipo": "coerenza", "valore_affermato": "60.630.729,89", "valore_atteso": "26.835.686,23",
                       "etichette": ["Recupero evasione IMU", "Recupero evasione"]}, self.T)
        self.assertEqual(e, "non_eseguibile")
        self.assertIn("26.835.686,23", m)

    def test_etichette_giuste_regge(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "60.630.729,89", "valore_atteso": "26.835.686,23",
                       "etichette": ["Recupero evasione IMU", "Titolo I residui"]}, self.T)
        self.assertEqual(e, "regge")

    def test_etichette_generiche_non_bastano(self):
        e, _ = esegui({"tipo": "coerenza", "valore_affermato": "60.630.729,89", "valore_atteso": "26.835.686,23",
                       "etichette": ["totale", "importo"]}, self.T)
        self.assertEqual(e, "non_eseguibile")


class TestTaraturaDichiarata(unittest.TestCase):
    def test_regge_dichiara_base_e_limite(self):
        from mariana.taratura_p3 import dichiarazione
        d = dichiarazione({"esito": "regge", "taratura": "P3v4-T5"}, "coerenza")
        self.assertIn("18 volte su 20", d)
        self.assertIn("almeno 70%", d)
        self.assertIn("rendiconti", d)
        self.assertIn("Non controlla", d)
        self.assertIn("verdetto non dipende", d)

    def test_incoerente_senza_percentuale(self):
        from mariana.taratura_p3 import dichiarazione
        d = dichiarazione({"esito": "incoerente"}, "temporale")
        self.assertIn("troppo pochi casi", d)
        self.assertNotIn("%", d)

    def test_nessun_esito_nessuna_frase(self):
        from mariana.taratura_p3 import dichiarazione
        self.assertIsNone(dichiarazione({"contraddizione": {"ancorata": True}}, "calcolo"))
        self.assertIsNone(dichiarazione(None, None))

    def test_numeri_coerenti(self):
        from mariana.taratura_p3 import REGGE
        tot = REGGE["tutti"]
        self.assertEqual(sum(REGGE[t][0] for t in ("coerenza", "temporale", "presenza")), tot[0])
        self.assertEqual(sum(REGGE[t][1] for t in ("coerenza", "temporale", "presenza")), tot[1])
        for k, n, lo, hi in REGGE.values():
            self.assertTrue(lo < k / n < hi)

    def test_nota_metodo_dichiara_soglia_mancata(self):
        from mariana.taratura_p3 import nota_metodo
        n = nota_metodo()
        self.assertIn("85%", n)
        self.assertIn("non cambia nessun verdetto", n)

