from mariana.pipeline import discipline
from mariana.rank_fonti import dominio_istituzionale
from mariana.schema import Verdict
from tests.test_rank_fonti import _payload


def _f(r): return r.ledger.findings[0]


def test_h_dichiarato_senza_citazione_diventa_h9():
    # la citazione dichiarata nel codice non è nel testo: H1 non è dimostrato -> H9 -> la condanna scende
    res = discipline(_payload(source_code={"A": "A1", "H": "H1", "V": "Vok", "R": "R2",
                                           "quote": "testo che non esiste nel documento"}))
    assert _f(res).verdict == Verdict.NEEDS_READING
    assert any("trattato come H9" in fl for fl in res.ledger.flags)


def test_h_con_citazione_letterale_resta():
    res = discipline(_payload(source_code={"A": "A1", "H": "H0", "V": "Vok", "R": "R2"}))
    assert _f(res).verdict in (Verdict.ARTIFACT_DEFECTIVE, Verdict.REDUCED)


def test_a_dichiarato_su_dominio_non_istituzionale_scende():
    res = discipline(_payload(sources=["https://www.blogdelfisco.example/articolo"],
                              source_code={"A": "A1", "H": "H1", "V": "Vok", "R": "R2"}))
    assert "A4·" in _f(res).base_errore
    assert any("non istituzionale" in fl for fl in res.ledger.flags)


def test_a_senza_url_diventa_a9():
    res = discipline(_payload(source_code={"A": "A2", "H": "H1", "V": "Vok", "R": "R2"}))
    assert "A9·" in _f(res).base_errore


def test_domini():
    assert dominio_istituzionale("https://eur-lex.europa.eu/legal-content/IT/TXT/?uri=CELEX:32016R0679")
    assert dominio_istituzionale("https://www.agenziaentrate.gov.it/portale/")
    assert not dominio_istituzionale("https://www.ipsoa.it/x")
    assert not dominio_istituzionale("https://europa.eu.example.com/")
