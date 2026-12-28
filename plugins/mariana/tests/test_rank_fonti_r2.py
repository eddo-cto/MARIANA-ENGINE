from mariana.pipeline import discipline
from mariana.rank_fonti import corroborazione
from mariana.schema import Verdict
from tests.test_rank_fonti import _payload, SRC


def _regge(**kw):
    p = _payload(**kw)
    p["findings"][0]["defense"] = {"attempted": True, "present": True,
                                   "fact": "il termine è dichiarato nel testo",
                                   "evidence": "Il termine è di 90 giorni."}
    return p


def _f(res):
    return res.ledger.findings[0]


def test_caso_di_controllo_regge():
    assert _f(discipline(_regge())).verdict == Verdict.ARTIFACT_HOLDS


def test_difesa_su_dato_non_letto_scende():
    p = _regge(); p["findings"][0]["defense"]["source_code"] = {"A": "A9", "H": "H9", "V": "V?", "R": "R2"}
    res = discipline(p)
    assert _f(res).verdict == Verdict.NEEDS_READING
    assert any("difesa non letta" in fl for fl in res.ledger.flags)


def test_difesa_letta_resta():
    p = _regge(); p["findings"][0]["defense"]["source_code"] = {"A": "A1", "H": "H0", "V": "Vok", "R": "R2"}
    assert _f(discipline(p)).verdict == Verdict.ARTIFACT_HOLDS


def test_copie_contano_una_volta():
    corr = [{"origin": "GU 2016", "value": "40", "A": "A2", "testo": "pari al 40 per cento"},
            {"origin": "", "value": "40", "A": "A4", "testo": "Pari al 40  per cento"},
            {"origin": "gu 2016", "value": "40", "A": "A4", "testo": "altro testo"}]
    cls, voci, origini = corroborazione(corr)
    assert (cls, voci, origini) == ("I2", 3, 1)


def test_due_origini_concordi():
    corr = [{"origin": "Gazzetta Ufficiale", "value": "40", "A": "A1"},
            {"origin": "Ministero", "value": "40", "A": "A2"}]
    assert corroborazione(corr)[0] == "I1"


def test_contraddetta_da_fonte_migliore_scende():
    base = _f(discipline(_payload()))
    assert base.verdict in (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED)
    corr = [{"origin": "blog", "value": "10", "A": "A4"}, {"origin": "Gazzetta Ufficiale", "value": "40", "A": "A1"}]
    res = discipline(_payload(corroborations=corr))
    assert _f(res).corroborazione == "I4" and _f(res).verdict == Verdict.NEEDS_READING


def test_conflitto_tra_pari_solo_registrato():
    corr = [{"origin": "Gazzetta Ufficiale", "value": "40", "A": "A1"}, {"origin": "blog", "value": "10", "A": "A4"}]
    a = _f(discipline(_payload()))
    res = discipline(_payload(corroborations=corr))
    assert _f(res).corroborazione == "I3" and _f(res).verdict == a.verdict
    assert any("I3" in fl for fl in res.ledger.flags)


def test_ripetizione_registrata():
    corr = [{"origin": "EUR-Lex", "value": "15", "A": "A1"}, {"origin": "eur-lex", "value": "15", "A": "A4"}]
    res = discipline(_payload(corroborations=corr))
    assert any(fl.startswith("RIPETIZIONE:") for fl in res.ledger.flags)
