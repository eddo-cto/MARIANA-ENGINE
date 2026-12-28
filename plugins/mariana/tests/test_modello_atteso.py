import unittest
from mariana import modello_atteso as M

SRC = "Interessi 2.101.451,66 su entrate 212.345.678,90. Residui iniziali Titolo I 82.257.395,05, riscossi 23.212.154,57. P8 52,10"


def est(**k):
    return {n: {"valore": v, "pagina": "17", "citazione": "..."} for n, v in k.items()}


class TestModelloAtteso(unittest.TestCase):
    def setUp(self):
        self.cat = M.carica("rendiconto_comuni_2022")

    def test_catalogo_valido_e_fonti(self):
        self.assertTrue(all(c["fonte"] in self.cat["fonti"] for c in self.cat["controlli"]))

    def test_soglia_e_indicatore(self):
        e = est(interessi_204="2.101.451,66", entrate_204="212.345.678,90", res_iniz_IMU=["12.958.500,76", "8.824.453,03"],
                risc_res_IMU=["401.859,61", "443.358,54"], P8_valore="52,10")
        src = SRC + " 12.958.500,76 8.824.453,03 401.859,61 443.358,54"
        r = {x["id"]: x for x in M.valuta(self.cat, e, e, src)["esiti"]}
        self.assertEqual(r["TUEL_204"]["esito"], "rispettata")
        self.assertEqual(r["RISC_RES_IMU"]["esito"], "da_valutare")
        self.assertAlmostEqual(r["RISC_RES_IMU"]["valore"], (401859.61 + 443358.54) / (12958500.76 + 8824453.03) * 100, places=2)
        self.assertEqual(r["DM_P8"]["esito"], "rispettata")
        self.assertEqual(r["DM_P1"]["esito"], "non_calcolabile")

    def test_input_discorde_o_non_ancorato_scartato(self):
        a = est(acc_comp_tit1="82.257.395,05", risc_comp_tit1="23.212.154,57")
        b = est(acc_comp_tit1="82.257.395,05", risc_comp_tit1="23.212.154,58")
        r = {x["id"]: x for x in M.valuta(self.cat, a, b, SRC)["esiti"]}
        self.assertEqual(r["RISC_COMP_T1"]["esito"], "non_calcolabile")
        self.assertIn("discordi", r["RISC_COMP_T1"]["motivo"])
        c = est(acc_comp_tit1="99.999.999,99", risc_comp_tit1="23.212.154,57")
        r = {x["id"]: x for x in M.valuta(self.cat, c, c, SRC)["esiti"]}
        self.assertIn("non compare nel testo", r["RISC_COMP_T1"]["motivo"])

    def test_soglia_superata(self):
        e = est(P8_valore="40,00")
        r = {x["id"]: x for x in M.valuta(self.cat, e, e, "P8 40,00")["esiti"]}
        self.assertEqual(r["DM_P8"]["esito"], "superata")

    def test_dichiarazioni(self):
        d = {"Q_ASSEVERAZIONE": {"dichiarato": "no"}, "Q_RIACCERTAMENTO": {"dichiarato": "si"},
             "Q_FCDE_METODO": {"dichiarato": "non_sciolto"}}
        r = {x["id"]: x for x in M.valuta(self.cat, d, d, "")["esiti"]}
        self.assertEqual(r["Q_ASSEVERAZIONE"]["esito"], "difforme")
        self.assertEqual(r["Q_RIACCERTAMENTO"]["esito"], "conforme")
        self.assertEqual(r["Q_FCDE_METODO"]["esito"], "non_sciolta")
        self.assertEqual(r["Q_COMPETENZA"]["esito"], "non_calcolabile")

    def test_indicatore_non_puo_avere_soglia(self):
        import json, tempfile
        bad = dict(self.cat); bad["controlli"] = [dict([x for x in self.cat["controlli"] if x["classe"] == "indicatore"][0], soglia=30)]
        p = tempfile.mktemp(suffix=".json"); json.dump(bad, open(p, "w"))
        with self.assertRaises(ValueError):
            M.carica(p)


if __name__ == "__main__":
    unittest.main()
