from mariana.pipeline import discipline
from mariana.rank_fonti import base_errore, normalizza
from mariana.schema import Verdict

SRC = "Il compenso del delegato è pari al 40 per cento del compenso base. Il termine è di 90 giorni."


def _payload(**kw):
    f = {"id": "F1", "element": "compenso", "taxonomy_cell": "inputs", "defect_class": "idiosyncratic_local",
         "posta": "medium", "cost_to_fix": "medium", "action": "correggere", "source_role": "verifier",
         "source_grade": 1,
         "accusation": {"text": "il testo dice 40, la fonte dice 10", "base": "reading",
                        "evidence": "pari al 40 per cento del compenso base"},
         "defense": {"attempted": True, "present": False},
         "attack": {"attempted": True, "vector": "novel: confronto con la fonte"}}
    f.update(kw)
    return {"artifact_name": "t", "source_text": SRC, "findings": [f], "declared_limits": ["test"]}


def _f(res):
    return res.ledger.findings[0]


def test_condanna_su_dato_non_letto_scende_a_needs_reading():
    base = _f(discipline(_payload()))
    assert base.verdict in (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED)  # il caso di controllo deve condannare
    res = discipline(_payload(source_code={"A": "A9", "H": "H9", "V": "V?", "R": "R2"}))
    assert _f(res).verdict == Verdict.NEEDS_READING
    assert "74%" in _f(res).base_errore
    assert any("H9" in fl for fl in res.ledger.flags)


def test_dato_letto_non_cambia_il_verdetto():
    a = _f(discipline(_payload()))
    b = _f(discipline(_payload(source_code={"A": "A1", "H": "H0", "V": "Vok", "R": "R2"})))
    assert a.verdict == b.verdict
    assert b.base_errore.startswith("A1·H0·Vok·R2")


def test_versione_superata_scende_a_needs_reading():
    base = _f(discipline(_payload()))
    assert base.verdict in (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED)
    res = discipline(_payload(source_code={"A": "A2", "H": "H1", "V": "Vx", "R": "R2"}))
    assert _f(res).verdict == Verdict.NEEDS_READING


def test_valore_fuori_vocabolario_trattato_come_peggiore():
    code, note = normalizza({"A": "A1", "H": "H7", "V": "Vok", "R": "R1"})
    assert code["H"] == "H9" and note


def test_riserva_versione_su_norma_senza_versione():
    res = discipline(_payload(defect_class="normative", authority_cited="DM 227/2015, art. 2"))
    assert any(fl.startswith("VERSIONE:") for fl in res.ledger.flags)
    res2 = discipline(_payload(defect_class="normative", authority_cited="DM 227/2015, art. 2",
                               norm_version="originale (GU 2016)"))
    assert not any(fl.startswith("VERSIONE:") for fl in res2.ledger.flags)


def test_basi_misurate():
    assert "2%" in base_errore({"A": "A4", "H": "H9", "V": "V?", "R": "R1"})
    assert "33%" in base_errore({"A": "A4", "H": "H9", "V": "V?", "R": "R3"})
    assert "non misurata" in base_errore({"A": "A4", "H": "H9", "V": "V?", "R": "R9"})


def test_copertura_nel_registro():
    res = discipline(_payload(source_code={"A": "A1", "H": "H0", "V": "Vok", "R": "R1"}))
    assert res.ledger.rank_coverage == {"A1·H0·Vok·R1": 1}
