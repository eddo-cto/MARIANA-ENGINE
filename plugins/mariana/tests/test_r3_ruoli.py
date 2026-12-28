from mariana.pipeline import discipline
from tests.test_rank_fonti import _payload, SRC


def _due_ruoli(**kw):
    p = _payload()
    f2 = dict(p["findings"][0]); f2["id"] = "F2"; f2["source_role"] = "propagator"
    p["findings"].append(f2); p.update(kw)
    return p


def test_ruoli_non_attestati_segnalati_e_duplicati_fusi():
    res = discipline(_due_ruoli())
    assert res.ledger.roles_blind is False
    assert any(fl.startswith("RUOLI NON CIECHI") for fl in res.ledger.flags)
    assert len(res.ledger.findings) == 1 and res.ledger.findings[0].corroborated_by == ["propagator"]
    assert any("NON indipendente" in fl for fl in res.ledger.flags)


def test_ruoli_attestati_ciechi():
    rr = [{"role": "verifier", "context_id": "agente-A", "input_sha256": "aa", "saw_roles": []},
          {"role": "propagator", "context_id": "agente-B", "input_sha256": "bb", "saw_roles": []}]
    res = discipline(_due_ruoli(role_runs=rr))
    assert res.ledger.roles_blind is True
    assert not any(fl.startswith("RUOLI NON CIECHI") for fl in res.ledger.flags)


def test_stesso_contesto_non_cieco():
    rr = [{"role": "verifier", "context_id": "X", "input_sha256": "aa"},
          {"role": "propagator", "context_id": "X", "input_sha256": "bb"}]
    assert discipline(_due_ruoli(role_runs=rr)).ledger.roles_blind is False


def test_un_solo_ruolo_nessun_giudizio():
    assert discipline(_payload()).ledger.roles_blind is None


def test_origini_due_livelli():
    corr = [{"origin": "Gazzetta", "value": "40", "A": "A1",
             "testo": "Il compenso del delegato alle vendite è pari al 40 per cento del compenso base."},
            {"origin": "blog", "value": "40", "A": "A4",
             "testo": "Il compenso del delegato alle vendite è pari al 40 per cento del compenso base!"},
            {"origin": "Gazzetta", "value": "40", "A": "A2", "testo": "Quaranta per cento."}]
    f = discipline(_payload(corroborations=corr)).ledger.findings[0]
    assert f.corroborazione_copie == {"verificate": 1, "ipotizzate": 1}
