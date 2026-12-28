import json, os, subprocess, sys, tempfile
from mariana.pipeline import discipline
from tests.test_rank_fonti import _payload

HERE = os.path.dirname(os.path.abspath(__file__)); SK = os.path.abspath(os.path.join(HERE, ".."))


def _governor_script(ledger_dict):
    sys.path.insert(0, os.path.join(SK, "scripts"))
    import importlib; g = importlib.import_module("governor_check"); importlib.reload(g)
    return g.verdict_from_ledger(ledger_dict)


def test_condanna_ridimensionata_non_e_esito_pulito():
    p = _payload(cost_to_fix="trivial")
    res = discipline(p)
    assert res.ledger.findings[0].verdict.value == "accusa_ridimensionata"
    testo = " ".join(c.finding for c in res.meta.checks)
    assert "suspiciously clean" not in testo
    _, _, note = _governor_script(json.loads(res.ledger.to_json()))
    assert not any("suspiciously clean" in n for n in note)


def test_script_e_nucleo_stesso_indice():
    for kw in ({}, {"cost_to_fix": "trivial"}):
        res = discipline(_payload(**kw))
        _, ac, _ = _governor_script(json.loads(res.ledger.to_json()))
        assert abs(ac - res.meta.apparent_coherence_score) < 1e-9


def test_marcatore_mai_dentro_il_motore():
    env = dict(os.environ, PYTHONPATH=SK); env.pop("MARIANA_OUT", None)
    subprocess.run([sys.executable, os.path.join(SK, "scripts", "run_core.py"), "--schema"], cwd=SK, env=env,
                   capture_output=True)
    assert not os.path.exists(os.path.join(SK, "mariana_out", ".audit_pending"))
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, os.path.join(SK, "scripts", "run_core.py"), "--schema"], cwd=d, env=env,
                       capture_output=True)
        assert os.path.exists(os.path.join(d, "mariana_out", ".audit_pending"))
