"""P5: grafo delle conseguenze su un rendiconto sintetico coerente (valori inventati)."""
import os
import sys
import unittest
from decimal import Decimal as D

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana.conseguenze import IDENTITA, analizza, chiusura, verifica  # noqa: E402


def base():
    n = {"cassa_1_1": D("1000.00"), "risc_res": D("300.00"), "risc_comp": D("2000.00"), "pag_res": D("250.00"),
         "pag_comp": D("1900.00"), "pag_az_esec": D("0.00"), "ra_res": D("400.00"), "ra_comp": D("150.00"),
         "rp_res": D("80.00"), "rp_comp": D("120.00"), "fpv_c": D("50.00"), "fpv_k": D("200.00"),
         "B": D("600.00"), "C": D("100.00"), "D": D("20.00"),
         "O1": D("500.00"), "acc_c": D("100.00"), "vinc_c": D("50.00"), "var_acc_c": D("10.00"),
         "Z1": D("200.00"), "acc_k": D("20.00"), "vinc_k": D("150.00"), "var_acc_k": D("-5.00"), "saldo_pf": D("0.00")}
    n["risc_tot"] = n["risc_res"] + n["risc_comp"]; n["pag_tot"] = n["pag_res"] + n["pag_comp"]
    n["cassa_31"] = n["cassa_1_1"] + n["risc_tot"] - n["pag_tot"] - n["pag_az_esec"]
    n["ra_tot"] = n["ra_res"] + n["ra_comp"]; n["rp_tot"] = n["rp_res"] + n["rp_comp"]
    n["A"] = n["cassa_31"] + n["ra_tot"] - n["rp_tot"] - n["fpv_c"] - n["fpv_k"]
    n["E"] = n["A"] - n["B"] - n["C"] - n["D"]
    n["O2"] = n["O1"] - n["acc_c"] - n["vinc_c"]; n["O3"] = n["O2"] - n["var_acc_c"]
    n["Z2"] = n["Z1"] - n["acc_k"] - n["vinc_k"]; n["Z3"] = n["Z2"] - n["var_acc_k"]
    n["W1"] = n["O1"] + n["Z1"] + n["saldo_pf"]
    n["acc_tot"] = n["acc_c"] + n["acc_k"]; n["vinc_tot"] = n["vinc_c"] + n["vinc_k"]
    n["var_acc"] = n["var_acc_c"] + n["var_acc_k"]
    n["W2"] = n["W1"] - n["acc_tot"] - n["vinc_tot"]; n["W3"] = n["W2"] - n["var_acc"]
    n.update({"saldo_comp": D("100.00"), "saldo_fpv": D("-50.00"), "saldo_res": D("20.00"), "av_appl": D("300.00")})
    n["av_non_appl"] = n["A"] - n["saldo_comp"] - n["saldo_fpv"] - n["saldo_res"] - n["av_appl"]
    return n


class Grafo(unittest.TestCase):
    def test_base_coerente(self):
        r = verifica(base())
        self.assertTrue(all(v["stato"] == "regge" for k, v in r.items() if k != "I15b"))   # I15b: variante senza FPV

    def test_refuso_locale(self):
        n = base(); vero = n["ra_res"]; n["ra_res"] = vero + D("90.00")
        r = analizza(n, "ra_res", n["ra_res"], vero)
        self.assertEqual(r["classe"], "refuso_locale"); self.assertEqual(r["conseguenze"], [])

    def test_errore_propagato_residui(self):
        n = base(); vero = n["ra_res"]; d = D("90.00")
        for k in ("ra_res", "ra_tot", "A", "E", "saldo_res"):   # v2: riaccertamento -> saldo gestione residui
            n[k] += d
        r = analizza(n, "ra_res", n["ra_res"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"ra_tot", "A", "E", "saldo_res"})
        self.assertNotIn("av_non_appl", {c["nodo"] for c in r["conseguenze"]})   # I15 non propaga

    def test_vincolate_equilibri_spostano_C_ed_E(self):   # addendum 8 (a)
        n = base(); vero = n["vinc_c"]; d = D("5.00")
        n["vinc_c"] += d; n["vinc_tot"] += d; n["C"] += d; n["E"] -= d
        for k in ("O2", "O3", "W2", "W3"): n[k] -= d
        r = analizza(n, "vinc_c", n["vinc_c"], vero, origine="composizione")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"vinc_tot", "C", "E", "O2", "O3", "W2", "W3"})

    def test_vincolate_solo_equilibri(self):             # addendum 8b: predefinito
        n = base(); vero = n["vinc_c"]; d = D("5.00")
        n["vinc_c"] += d; n["vinc_tot"] += d
        for k in ("O2", "O3", "W2", "W3"): n[k] -= d
        r = analizza(n, "vinc_c", n["vinc_c"], vero)
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"vinc_tot", "O2", "O3", "W2", "W3"})

    def test_accantonata_in_sede_di_rendiconto(self):     # addendum 8 (a)
        n = base(); vero = n["B"]; d = D("15.00")
        n["B"] += d; n["E"] -= d; n["var_acc_c"] += d; n["var_acc"] += d; n["O3"] -= d; n["W3"] -= d
        r = analizza(n, "B", n["B"], vero, origine="rendiconto", parte="corrente")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"E", "var_acc_c", "var_acc", "O3", "W3"})

    def test_variante_regionale_W1(self):                # addendum 8 (b)
        n = base(); n["saldo_pf"] = D("1000.00")        # già incluso in Z1: W1 stampato = O1 + Z1
        vero = n["W1"]; n["W1"] += D("40.00")            # refuso
        self.assertEqual(analizza(n, "W1", n["W1"], vero)["classe"], "refuso_locale")

    def test_accantonata_propaga_solo_su_E(self):
        n = base(); vero = n["B"]; n["B"] -= D("40.00"); n["E"] += D("40.00")
        r = analizza(n, "B", n["B"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual([c["nodo"] for c in r["conseguenze"]], ["E"])

    def test_cambio_di_segno_E(self):
        n = base()                                   # documento coerente con E positivo
        vero = n["B"] + n["E"] + D("1.00")           # accantonamento vero più alto: E vero = -1,00
        r = analizza(n, "B", n["B"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertTrue(any(e["nodo"] == "E" and e["ricalcolato"] == "-1.00" for e in r["esiti_legge"]))

    def test_equilibri_a_catena(self):
        n = base(); vero = n["O1"]; d = D("-30.00")
        for k in ("O1", "O2", "O3", "W1", "W2", "W3"):
            n[k] += d
        r = analizza(n, "O1", n["O1"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"O2", "O3", "W1", "W2", "W3"})

    def test_variazione_accantonamenti_capitale(self):
        n = base(); vero = n["var_acc_k"]; d = D("7.00")
        n["var_acc_k"] += d; n["Z3"] -= d; n["var_acc"] += d; n["W3"] -= d
        r = analizza(n, "var_acc_k", n["var_acc_k"], vero)
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"Z3", "var_acc", "W3"})

    def test_refuso_su_nodo_terminale(self):            # v2 (c): si vede dall'identità a monte
        n = base(); vero = n["W3"]; n["W3"] += D("5.00")
        self.assertEqual(analizza(n, "W3", n["W3"], vero)["classe"], "refuso_locale")

    def test_refuso_su_conciliazione(self):              # v2 (c): I15 di controllo serve alla classe
        n = base(); vero = n["av_appl"]; n["av_appl"] += D("12.00")
        r = analizza(n, "av_appl", n["av_appl"], vero)
        self.assertEqual(r["classe"], "refuso_locale"); self.assertEqual(r["conseguenze"], [])

    def test_fpv_corrente_entra_negli_equilibri(self):   # v2 (b)
        n = base(); vero = n["fpv_c"]; d = D("25.00")
        n["fpv_c"] += d
        for k in ("A", "E", "O1", "O2", "O3", "W1", "W2", "W3", "saldo_fpv"):
            n[k] -= d
        n["av_non_appl"] = n["A"] - n["saldo_comp"] - n["saldo_fpv"] - n["saldo_res"] - n["av_appl"]
        r = analizza(n, "fpv_c", n["fpv_c"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"A", "E", "O1", "O2", "O3", "W1", "W2", "W3", "saldo_fpv"})

    def test_pagamento_cassa_non_cambia_il_risultato(self):   # v2 (b), origine cassa
        n = base(); vero = n["pag_comp"]; d = D("30.00")
        n["pag_comp"] += d; n["pag_tot"] += d; n["cassa_31"] -= d; n["rp_comp"] -= d; n["rp_tot"] -= d
        r = analizza(n, "pag_comp", n["pag_comp"], vero, origine="cassa")
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"pag_tot", "cassa_31", "rp_comp", "rp_tot"})

    def test_pagamento_competenza_capitale(self):        # v2 (b), origine competenza
        n = base(); vero = n["pag_comp"]; d = D("30.00")
        for k in ("pag_comp", "pag_tot"): n[k] += d
        for k in ("cassa_31", "A", "E", "saldo_comp", "Z1", "Z2", "Z3", "W1", "W2", "W3"): n[k] -= d
        r = analizza(n, "pag_comp", n["pag_comp"], vero, origine="competenza", parte="capitale")
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]},
                         {"pag_tot", "cassa_31", "A", "E", "saldo_comp", "Z1", "Z2", "Z3", "W1", "W2", "W3"})

    def test_flusso_senza_origine_non_decide_le_conseguenze(self):
        n = base(); vero = n["pag_comp"]; n["pag_comp"] += D("30.00"); n["pag_tot"] += D("30.00")
        r = analizza(n, "pag_comp", n["pag_comp"], vero)
        self.assertEqual(r["conseguenze"], []); self.assertIn("origine", r["motivo"])

    def test_incoerenza_preesistente_non_e_conseguenza(self):   # v2 (a)
        n = base(); n["A"] += D("20.00")                 # il documento ha già 20 € di scarto su A
        vero = n["ra_res"]; n["ra_res"] += D("500.00")   # refuso
        r = analizza(n, "ra_res", n["ra_res"], vero)
        self.assertEqual(r["classe"], "refuso_locale"); self.assertEqual(r["conseguenze"], [])

    def test_errore_propagato_su_un_totale(self):        # addendum 6b
        n = base(); n["A"] += D("20.00"); n["E"] += D("20.00")   # documento con scarto preesistente
        vero = n["ra_tot"]; d = D("700.00")
        for k in ("ra_tot", "A", "E"): n[k] += d               # il totale è sbagliato e propagato
        r = analizza(n, "ra_tot", n["ra_tot"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"A", "E"})

    def test_riga_non_stampata_che_non_cambia(self):    # addendum 7 (i)
        n = base(); del n["saldo_pf"]; vero = n["O1"]; d = D("-30.00")
        for k in ("O1", "O2", "O3", "W1", "W2", "W3"): n[k] += d
        r = analizza(n, "O1", n["O1"], vero)
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"O2", "O3", "W1", "W2", "W3"})

    def test_refuso_di_segno_su_esito(self):             # addendum 7 (ii)
        n = base(); vero = n["W2"]; n["W2"] = -vero
        r = analizza(n, "W2", n["W2"], vero)
        self.assertEqual(r["classe"], "refuso_locale"); self.assertEqual([e["nodo"] for e in r["esiti_legge"]], ["W2"])

    def test_conciliazione_gia_sbilanciata_non_prova(self):   # addendum 7 (iii)
        n = base(); n["av_non_appl"] += D("400000.00")   # sbilancio del documento molto più grande dell'errore
        vero = n["av_appl"]; n["av_appl"] += D("18000.00")
        self.assertEqual(analizza(n, "av_appl", n["av_appl"], vero)["classe"], "non_decidibile")

    def test_rilievo_neutro_nessuna_conseguenza(self):   # E6
        n = base(); n["A"] += D("20.00")
        for k, v in list(n.items()):
            r = analizza(n, k, v, v, origine="cassa", parte="corrente")
            self.assertEqual(r["conseguenze"] + r["conseguenze_se_propagato"], [], k)

    def test_nodo_mancante(self):
        n = base(); vero = n["B"]; n["B"] += D("5.00"); del n["E"]
        r = analizza(n, "B", n["B"], vero)
        self.assertEqual(r["classe"], "non_decidibile"); self.assertIn("E", r["a_valle_non_stampati"])

    def test_arrotondamento_tollerato(self):
        n = base(); n["A"] += D("0.03")      # <= 0,01 x 6 termini
        self.assertEqual(verifica(n)["I6"]["stato"], "regge")

    def test_orientamento(self):
        derivati = [d for d, _, p in IDENTITA.values() if p]
        self.assertEqual(len(derivati), len(set(derivati)))   # un solo modo di calcolare ogni derivato
        self.assertEqual(chiusura("cassa_1_1"), ["cassa_31", "A", "E"])


if __name__ == "__main__":
    unittest.main()


class TestV5RigheFacoltative(unittest.TestCase):
    """addendum 9: fpv_af in I6, dis_preg nel riepilogo, righe facoltative = 0 se assenti."""

    def _base(self):
        return {"cassa_31": "100", "ra_tot": "50", "rp_tot": "30", "fpv_c": "5", "fpv_k": "10", "A": "105",
                "saldo_comp": "40", "saldo_fpv": "-15", "saldo_res": "30", "av_appl": "50"}

    def test_assenti_non_rompono(self):
        from mariana.conseguenze import verifica
        r = verifica(self._base())
        self.assertEqual(r["I6"]["stato"], "regge")
        self.assertEqual(r["I15"]["stato"], "regge")

    def test_fpv_af_stampato_entra_in_I6(self):
        from mariana.conseguenze import verifica
        n = self._base(); n["fpv_af"] = "7"
        self.assertEqual(verifica(n)["I6"]["stato"], "rotta")
        n["A"] = "98"; n["saldo_comp"] = "33"
        self.assertEqual(verifica(n)["I6"]["stato"], "regge")

    def test_dis_preg_chiude_il_riepilogo(self):
        from mariana.conseguenze import verifica
        n = self._base(); n["A"] = "5"; n["cassa_31"] = "0"; n["dis_preg"] = "-100"
        self.assertEqual(verifica(n)["I15"]["stato"], "regge")

    def test_zero_assunto_sbagliato_si_vede(self):
        # se la riga c'era ed era 20, l'identità risulta rotta: nessuna falsa conferma
        from mariana.conseguenze import verifica
        n = self._base(); n["A"] = "85"
        self.assertEqual(verifica(n)["I6"]["stato"], "rotta")

    def test_refuso_decidibile_con_riga_assente(self):
        from mariana.conseguenze import analizza
        n = {"cassa_1_1": "10", "risc_tot": "50", "pag_tot": "20", "cassa_31": "40"}
        r = analizza(n, "cassa_1_1", "11", "10")
        self.assertEqual(r["classe"], "refuso_locale")
        self.assertIn("pag_az_esec", r["righe_assunte_zero"])
        self.assertNotIn("pag_az_esec", [c["nodo"] for c in r["conseguenze_se_propagato"]])


class TestV6EsitiPossibili(unittest.TestCase):
    """addendum 10: un non decidibile non nasconde un esito di legge che può cambiare segno."""

    def _tab(self):
        # composizione e equilibri minimi: A=100, B=60, C=D=0, E=40; W3 = 30
        return {"A": "100", "B": "60", "C": "0", "D": "0", "E": "40",
                "O1": "100", "acc_c": "0", "vinc_c": "0", "O2": "100", "var_acc_c": "70", "O3": "30",
                "Z1": "0", "acc_k": "0", "vinc_k": "0", "Z2": "0", "var_acc_k": "0", "Z3": "0",
                "saldo_pf": "0", "W1": "100", "acc_tot": "0", "vinc_tot": "0", "W2": "100", "var_acc": "70", "W3": "30"}

    def test_parte_mancante_esito_possibile(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "B", "60", "110", origine="rendiconto")    # parte non dichiarata
        self.assertEqual(r["classe"], "non_decidibile")
        self.assertEqual(r["esiti_legge"], [])
        poss = {e["nodo"]: e for e in r["esiti_legge_possibili"]}
        self.assertIn("W3", poss)                                            # B +50 => var_acc +50: W3 30 -> -20
        self.assertIn("E", poss)                                             # E 40 -> -10
        self.assertEqual({v["parte"] for v in poss["W3"]["varianti"]}, {"corrente", "capitale"})

    def test_parte_dichiarata_nessun_campo_possibile(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "B", "60", "110", origine="rendiconto", parte="corrente")
        if r["classe"] != "non_decidibile":
            self.assertEqual(r["esiti_legge_possibili"], [])

    def test_decisi_mai_possibili(self):
        from mariana.conseguenze import analizza
        n = {"cassa_1_1": "10", "risc_tot": "50", "pag_tot": "20", "cassa_31": "40"}
        r = analizza(n, "cassa_1_1", "11", "10")
        self.assertEqual(r["classe"], "refuso_locale")
        self.assertEqual(r["esiti_legge_possibili"], [])

    def test_nessun_cambio_nessun_allarme(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "B", "60", "59", origine="rendiconto")
        self.assertEqual(r["esiti_legge_possibili"], [])


class TestV7AvanzoApplicato(unittest.TestCase):
    """addendum 11: l'importo applicato entra negli equilibri e riduce l'avanzo non applicato."""

    def _tab(self):
        # conciliazione: A = 20 + 0 + 10 + 50 + 20 = 100; equilibri con utilizzo avanzo già in O1 = 10
        return {"A": "100", "saldo_comp": "20", "saldo_fpv": "0", "saldo_res": "10", "av_appl": "50",
                "av_non_appl": "20", "O1": "10", "acc_c": "0", "vinc_c": "0", "O2": "10", "var_acc_c": "0",
                "O3": "10", "Z1": "0", "acc_k": "0", "vinc_k": "0", "Z2": "0", "var_acc_k": "0", "Z3": "0",
                "saldo_pf": "0", "W1": "10", "acc_tot": "0", "vinc_tot": "0", "W2": "10", "var_acc": "0", "W3": "10"}

    def test_rendiconto_corrente(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "av_appl", "50", "20", origine="rendiconto", parte="corrente")
        self.assertEqual(r["classe"], "errore_propagato")
        cons = {c["nodo"]: c["ricalcolato"] for c in r["conseguenze"]}
        self.assertEqual(cons["O1"], "-20")
        self.assertEqual(cons["av_non_appl"], "50")
        self.assertNotIn("A", cons)                                   # il risultato non cambia
        self.assertEqual({e["nodo"] for e in r["esiti_legge"]}, {"W1", "W2", "W3"})

    def test_rendiconto_capitale(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "av_appl", "50", "20", origine="rendiconto", parte="capitale")
        cons = {c["nodo"] for c in r["conseguenze"]}
        self.assertIn("Z1", cons); self.assertNotIn("O1", cons)

    def test_solo_riepilogo_nessun_arco(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "av_appl", "50", "20", origine="riepilogo")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]} & {"O1", "Z1", "W1", "W3", "av_non_appl"}, set())

    def test_origine_mancante_non_decide_ma_segnala(self):
        from mariana.conseguenze import analizza
        r = analizza(self._tab(), "av_appl", "50", "20")
        self.assertEqual(r["classe"], "non_decidibile")
        poss = {e["nodo"]: e for e in r["esiti_legge_possibili"]}
        self.assertIn("W3", poss)
        self.assertEqual({(v["origine"], v["parte"]) for v in poss["W3"]["varianti"]},
                         {("rendiconto", "corrente"), ("rendiconto", "capitale")})
