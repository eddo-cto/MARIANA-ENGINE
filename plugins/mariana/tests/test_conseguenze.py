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
        self.assertTrue(all(r["stato"] == "regge" for r in verifica(base()).values()))

    def test_refuso_locale(self):
        n = base(); vero = n["ra_res"]; n["ra_res"] = vero + D("90.00")
        r = analizza(n, "ra_res", n["ra_res"], vero)
        self.assertEqual(r["classe"], "refuso_locale"); self.assertEqual(r["conseguenze"], [])

    def test_errore_propagato_residui(self):
        n = base(); vero = n["ra_res"]; d = D("90.00")
        for k in ("ra_res", "ra_tot", "A", "E"):
            n[k] += d
        r = analizza(n, "ra_res", n["ra_res"], vero)
        self.assertEqual(r["classe"], "errore_propagato")
        self.assertEqual({c["nodo"] for c in r["conseguenze"]}, {"ra_tot", "A", "E"})
        self.assertNotIn("av_non_appl", {c["nodo"] for c in r["conseguenze"]})   # I15 non propaga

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

    def test_nodo_terminale_non_decidibile(self):
        n = base(); vero = n["W3"]; n["W3"] += D("5.00")
        self.assertEqual(analizza(n, "W3", n["W3"], vero)["classe"], "non_decidibile")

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
