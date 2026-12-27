"""Lotto 2A, V1: un valore fuori vocabolario rende la corsa INVALID_RUN invece di diventare un default silenzioso."""
import copy, unittest
from mariana.pipeline import discipline
from mariana.vocabolario import errori_vocabolario

SRC = "La relazione cita la norma di riferimento in modo esplicito. Il calcolo e' nel prospetto allegato."
F = {"id": "F01", "element": "E", "taxonomy_cell": "inputs", "defect_class": "lookup", "posta": "low",
     "cost_to_fix": "trivial", "source_grade": 1,
     "accusation": {"text": "t", "base": "reading",
                    "evidence": "La relazione cita la norma di riferimento in modo esplicito.", "sections": ["§1"]},
     "defense": {"attempted": True, "present": False}, "attack": {"attempted": True, "vector": "v"},
     "action": "correggere", "declared_limit": "l"}


def payload(**over):
    f = copy.deepcopy(F); f.update(over)
    return {"artifact_name": "t", "artifact_id": "voc", "source_text": SRC, "max_posta": "low", "findings": [f]}


class Vocabolario(unittest.TestCase):
    def test_payload_valido_senza_errori(self):
        self.assertEqual(errori_vocabolario(payload()), [])
        L = discipline(payload()).ledger   # (il payload minimo è INVALID per la regola A+B, non per il vocabolario)
        self.assertFalse(any("VOCABOLARIO" in x for x in L.flags))
        self.assertNotIn("vocabulary_errors", L.run_manifest)

    def test_maiuscole_e_spazi_ammessi(self):
        self.assertEqual(errori_vocabolario(payload(posta=" LOW ", cost_to_fix="Trivial")), [])

    def test_caso_v47_major(self):
        L = discipline(payload(cost_to_fix="major")).ledger
        self.assertEqual(L.completion_state, "INVALID_RUN")
        self.assertTrue(any("VOCABOLARIO NON RICONOSCIUTO" in x and "major" in x for x in L.flags))
        self.assertEqual(L.run_manifest["vocabulary_errors"][0]["campo"], "cost_to_fix")

    def test_tutti_i_campi_controllati(self):
        casi = {"posta": "critical", "defect_class": "statistical", "action_state": "chiuso",
                "temporal_status": "boh", "taxonomy_cell": "premesse"}
        for campo, val in casi.items():
            e = errori_vocabolario(payload(**{campo: val}))
            self.assertEqual([x["campo"] for x in e], [campo], campo)
        p = payload(); p["findings"][0]["accusation"]["base"] = "intuition"
        self.assertEqual([x["campo"] for x in errori_vocabolario(p)], ["accusation.base"])
        p = payload(); p["max_posta"] = "altissima"
        self.assertEqual([x["campo"] for x in errori_vocabolario(p)], ["max_posta"])

    def test_nessuna_correzione_automatica(self):
        L = discipline(payload(posta="critical")).ledger
        self.assertEqual(L.completion_state, "INVALID_RUN")


if __name__ == "__main__":
    unittest.main()
