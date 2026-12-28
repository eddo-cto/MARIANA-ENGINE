import unittest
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


class TestD2(unittest.TestCase):
    def test_citazioni_sovrapposte_fuse_solo_tra_ruoli_diversi(self):
        from types import SimpleNamespace as S
        from mariana.attestazione_ruoli import fondi_duplicati
        src = "Il totale dei costi del 2021 è pari a 1.250.000 euro secondo la tabella 4 allegata alla relazione."
        def F(i, r, ev):
            return S(id=i, source_role=r, corroborated_by=[], accusation=S(evidence=ev, execution=None))
        fs = [F("a", "verifier", "Il totale dei costi del 2021 è pari a 1.250.000 euro"),
              F("b", "propagator", "costi del 2021 è pari a 1.250.000 euro secondo la tabella 4"),
              F("c", "verifier", "costi del 2021 è pari a 1.250.000 euro secondo la tabella")]
        tenuti, note = fondi_duplicati(fs, True, src)
        self.assertEqual([f.id for f in tenuti], ["a", "c"])  # c è dello stesso ruolo di a: non fuso
        self.assertIn("propagator", tenuti[0].corroborated_by)


class TestD3(unittest.TestCase):
    def _L(self, coppie):
        from types import SimpleNamespace as S
        from mariana.schema import Verdict, Posta
        fs = [S(id=i, source_role=r, verdict=getattr(Verdict, v), posta=getattr(Posta, p.upper()), corroborated_by=[])
              for i, r, v, p in coppie]
        return S(findings=list(fs)), fs

    def test_condanna_e_regge_vanno_all_esperto(self):
        from mariana.attestazione_ruoli import risolvi_duplicati
        from mariana.schema import Verdict
        L, fs = self._L([("a", "verifier", "ARTIFACT_HOLDS", "low"), ("b", "propagator", "ARTIFACT_DEFECTIVE", "high")])
        note = risolvi_duplicati(L, [fs], True)
        self.assertEqual([f.id for f in L.findings], ["b"]); self.assertEqual(L.findings[0].verdict, Verdict.NEEDS_EXPERT)
        self.assertIn("DUPLICATI DISCORDI", note[0])

    def test_condanna_vince_su_aperto_e_posta_massima(self):
        from mariana.attestazione_ruoli import risolvi_duplicati
        from mariana.schema import Verdict, Posta
        L, fs = self._L([("a", "verifier", "NEEDS_READING", "high"), ("b", "oracle", "REDUCED", "low"),
                         ("c", "propagator", "REDUCED", "medium")])
        risolvi_duplicati(L, [fs], True)
        self.assertEqual(len(L.findings), 1); f = L.findings[0]
        self.assertEqual(f.verdict, Verdict.REDUCED); self.assertEqual(f.posta, Posta.MEDIUM)

    def test_aperto_vince_su_regge(self):
        from mariana.attestazione_ruoli import risolvi_duplicati
        from mariana.schema import Verdict
        L, fs = self._L([("a", "verifier", "ARTIFACT_HOLDS", "low"), ("b", "oracle", "NEEDS_READING", "low")])
        risolvi_duplicati(L, [fs], True)
        self.assertEqual(L.findings[0].verdict, Verdict.NEEDS_READING)
