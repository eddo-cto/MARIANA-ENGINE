import unittest
from mariana.referto import classifica, sintesi, manifesto, genera_html
from mariana.referto_guard import check_referto_consistency


def F(i, v, posta="low", cell="inputs", **kw):
    d = {"id": i, "verdict": v, "posta": posta, "taxonomy_cell": cell, "accusation": {"text": "a"}, "defense": {}}
    d.update(kw)
    return d


class TestReferto(unittest.TestCase):
    def L(self):
        return {"artifact_name": "x", "evidence_base": ["doc"], "flags": [], "root_support": [],
                "findings": [F("A", "accusa_vince", "high"), F("B", "accusa_ridimensionata", "medium"),
                             F("C", "artefatto_regge"), F("D", "da_leggere", "high"), F("E", "conteso"),
                             F("G", "artefatto_regge", requires_docs=["manca"]),
                             F("H", "artefatto_regge", defense={"source_code": {"A": "A1", "H": "H0", "V": "Vok", "R": "R1"}}),
                             F("Z", "accusa_vince", superseded_by="A")],
                "defense_holds": [{"id": "C"}]}

    def test_classi(self):
        L = self.L()
        q = {f["id"]: classifica(f, L)[0] for f in L["findings"]}
        self.assertEqual(q["A"], "rosso"); self.assertEqual(q["B"], "giallo")
        self.assertEqual(q["C"], "bianco")  # regge solo sulla difesa
        self.assertEqual(q["G"], "bianco")  # documento mancante
        self.assertEqual(q["H"], "verde"); self.assertEqual(q["D"], "bianco"); self.assertEqual(q["E"], "bianco")

    def test_tassi_e_affidabilita(self):
        s = sintesi(self.L())
        self.assertEqual(s["totale"], 7)  # superseded escluso
        self.assertAlmostEqual(sum(q["tasso"] for q in s["quadranti"].values()), 1.0)
        self.assertEqual(s["quadranti"]["verde"]["tarati"], 1)
        self.assertIn("affidabilita", s["quadranti"]["verde"])

    def test_gravita_non_decide_la_condanna(self):
        L = self.L()
        for p in ("low", "medium", "high"):
            self.assertEqual(classifica(F("X", "da_leggere", p), L)[0], "bianco")
            self.assertEqual(classifica(F("X", "conteso", p), L)[0], "bianco")

    def test_manifesto_passa_la_guardia_e_html(self):
        L = self.L()
        self.assertEqual(check_referto_consistency(L, manifesto(L)), [])
        h = genera_html(L, governor="  reliability verdict: NOT_INTERNALLY_VERIFIABLE")
        self.assertIn("<svg", h); self.assertIn("NOT_INTERNALLY_VERIFIABLE", h)
        self.assertEqual(h, genera_html(L, governor="  reliability verdict: NOT_INTERNALLY_VERIFIABLE"))  # deterministico


class TestScartate(unittest.TestCase):
    def test_ipotesi_scartate_fuori_dai_quadranti(self):
        L = {"artifact_name": "x", "evidence_base": [], "flags": [], "root_support": [], "defense_holds": [],
             "findings": [F("A", "artefatto_regge"), F("B", "artefatto_regge", action_state="deliberately_discarded"),
                          F("C", "accusa_vince", "high")]}
        s = sintesi(L)
        self.assertEqual(s["totale"], 2); self.assertEqual(s["quadranti"]["verde"]["n"], 1)
        self.assertIn("scartato di proposito", genera_html(L))


if __name__ == "__main__":
    unittest.main()
