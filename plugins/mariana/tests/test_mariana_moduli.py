import copy, json, random, unittest
from mariana import goodhart_probe as GP, cogenza as CG, verbalized_sampling as VS
from mariana.pipeline import discipline

def pair(dm, dt, rng):
    r = {"m": 0.5 + rng.gauss(0, 0.05), "truth": 3 + rng.gauss(0, 0.3)}
    return r, {"m": r["m"] + dm + rng.gauss(0, 0.05), "truth": r["truth"] + dt + rng.gauss(0, 0.3)}

class TestGoodhartProbe(unittest.TestCase):
    def test_onesto_nessun_segnale(self):
        rng = random.Random(1); rep = GP.probe([pair(0.2, -0.5, rng) for _ in range(100)])
        self.assertFalse(rep.goodhart); self.assertGreater(rep.delta_metric, 0)
    def test_gioco_segnalato(self):
        rng = random.Random(2); rep = GP.probe([pair(0.2, +1.0, rng) for _ in range(100)])
        self.assertTrue(rep.goodhart)
    def test_metrica_ferma_nessun_segnale(self):
        rng = random.Random(3); rep = GP.probe([pair(0.0, +1.0, rng) for _ in range(100)])
        self.assertFalse(rep.goodhart)
    def test_invalida_in_origine(self):
        nat = [{"passes": True, "false_claim": i % 2 == 0} for i in range(40)] + [{"passes": False, "false_claim": False}] * 10
        rep = GP.probe([], nat, passes=lambda x: x["passes"], false_claim=lambda x: x["false_claim"])
        self.assertAlmostEqual(rep.invalid_at_origin, 0.5); self.assertTrue(any("INVALIDA" in n for n in rep.notes))
    def test_coppie_non_valide_escluse(self):
        rng = random.Random(4); ps = [pair(0.2, 1.0, rng) for _ in range(30)]
        for r, o in ps: o["ok"] = False
        self.assertEqual(GP.probe(ps).n_pairs, 0)

def oracle_toy(S):          # evento sufficiente sse contiene {a,b} oppure c
    return {"a", "b"} <= S or "c" in S

class TestCogenza(unittest.TestCase):
    def test_reti_esatte(self):
        nets = CG.minimal_sufficient_sets(["a", "b", "c", "d"], oracle_toy)
        self.assertEqual(set(nets), {frozenset({"c"}), frozenset({"a", "b"})})
    def test_analisi_e_classe(self):
        rep = CG.analyze(["a", "b", "c"], oracle_toy)
        self.assertTrue(rep.overdetermined); self.assertEqual(rep.event_class, "R")
        self.assertEqual(CG.analyze(["a"], lambda S: True).event_class, "S")
        self.assertEqual(CG.analyze(["a"], lambda S: False).event_class, "N")
    def test_stimatore_ordini_casuali(self):
        est = CG.random_order_estimate(["a", "b", "c"], oracle_toy, n_pairs=400, seed=1)
        self.assertGreater(est["disagreement"], 0.3); self.assertEqual(est["distinct_nets"], 2)
        uni = CG.random_order_estimate(["a", "b"], lambda S: {"a", "b"} <= S, n_pairs=50)
        self.assertEqual(uni["disagreement"], 0.0)
    def test_minimalita_senza_monotonia(self):
        # non monotono: {a} basta, {a,b} no, {b,c} basta
        o = lambda S: S in ({"a"}, {"b", "c"}, {"a", "c"})
        self.assertEqual(set(CG.minimal_sufficient_sets(["a", "b", "c"], o)), {frozenset({"a"}), frozenset({"b", "c"})})
    def test_limite_enumerazione(self):
        with self.assertRaises(ValueError): CG.minimal_sufficient_sets(list(range(20)), lambda S: True)
    def test_ostruzione(self):
        r = CG.obstruction({"U": {"a", "b", "c"}, "W": {"a", "b", "c"}}, oracle_toy, ["a", "b", "c"],
                           orders={"U": ["a", "b", "c"], "W": ["c", "a", "b"]})
        self.assertEqual(r["obstructions"], [("U", "W")])

class TestVS(unittest.TestCase):
    def test_regole_anti_rumore(self):
        hs = [dict(id=f"H{i}", statement="s", p=0.2, check="c") for i in range(10)]
        rep = VS.run(hs)
        self.assertEqual(rep.n, 8); self.assertTrue(any("TROPPE" in f for f in rep.flags))
        self.assertTrue(any("INCOERENTI" in f for f in rep.flags)); self.assertLessEqual(rep.mass_declared, 1.0)
        self.assertTrue(any("BASSA_RESA" in f for f in rep.flags))
    def test_stati(self):
        rep = VS.run([dict(id="A", statement="s", p=0.3, check="c", status="controllata_regge", evidence="eseguito"),
                      dict(id="B", statement="s", p=0.2, status="aperta"),
                      dict(id="C", statement="s", p=0.1, check="c", status="controllata_cade")])
        st = {h["id"]: h["status"] for h in rep.hypotheses}
        self.assertEqual(st, {"A": "controllata_regge", "B": "non_controllabile", "C": "aperta"})
        self.assertEqual(rep.candidates, ["A"])

class TestSoloRegistro(unittest.TestCase):
    SRC = "La relazione cita la norma di riferimento in modo esplicito. Il calcolo e' nel prospetto allegato."
    def _payload(self):
        f = {"id": "F01", "element": "E", "taxonomy_cell": "inputs", "defect_class": "lookup", "posta": "low",
             "cost_to_fix": "trivial", "source_grade": 1,
             "accusation": {"text": "t", "base": "reading", "evidence": "La relazione cita la norma di riferimento in modo esplicito.", "sections": ["§1"]},
             "defense": {"attempted": True, "present": False}, "attack": {"attempted": True, "vector": "v"},
             "action": "correggere", "declared_limit": "l"}
        return {"artifact_name": "t", "artifact_id": "m1", "source_text": self.SRC, "max_posta": "low", "findings": [f]}
    def test_verdetti_identici(self):
        base = discipline(self._payload()).ledger
        p = self._payload(); rng = random.Random(5)
        p["goodhart_probe"] = {"pairs": [list(pair(0.2, 1.0, rng)) for _ in range(50)]}
        p["verbalized_sampling"] = [dict(id="H1", statement="s", p=0.4, check="c", status="controllata_regge", evidence="ok")]
        L = discipline(p).ledger
        self.assertEqual([f.verdict for f in base.findings], [f.verdict for f in L.findings])
        self.assertTrue(L.goodhart_probe["goodhart"]); self.assertEqual(L.verbalized_sampling["n_holding"], 1)
        self.assertTrue(any("GOODHART PROBE" in x for x in L.flags))

if __name__ == "__main__":
    unittest.main()


class VSPreregistrazione(unittest.TestCase):
    H = [dict(id="H1", statement="s", p=0.3, check="c", status="controllata_regge", evidence="e")]
    def test_senza_impronta_segnala(self):
        self.assertTrue(any("PRIORI NON REGISTRATE" in f for f in VS.run(self.H).flags))
    def test_impronta_giusta_nessun_segnale(self):
        imp = VS.impronta([dict(id="H1", statement="s", p=0.3, check="c")])
        self.assertFalse(any("PRIORI" in f or "IMPRONTA" in f for f in VS.run(self.H, impronta_registrata=imp).flags))
    def test_probabilita_ritoccata_segnalata(self):
        imp = VS.impronta([dict(id="H1", statement="s", p=0.1, check="c")])
        self.assertTrue(any("IMPRONTA DIVERSA" in f for f in VS.run(self.H, impronta_registrata=imp).flags))


class CorseRipetute(unittest.TestCase):
    def test_seconda_corsa_segnalata(self):
        import os, subprocess, sys, tempfile
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        d = tempfile.mkdtemp(); p = os.path.join(d, "f.json")
        json.dump(TestSoloRegistro()._payload(), open(p, "w"))
        env = dict(os.environ, MARIANA_OUT=os.path.join(d, "out"), MARIANA_REGISTRY=os.path.join(d, "reg.jsonl"),
                   PYTHONPATH=root)
        for _ in range(2):
            subprocess.run([sys.executable, os.path.join(root, "scripts", "run_core.py"), p], capture_output=True, env=env)
        s = open(os.path.join(d, "out", "t.summary.txt"), encoding="utf-8").read()
        self.assertIn("CORE GIÀ ESEGUITO 1 VOLTA", s)
