"""Le routine corollarie devono essere raggiungibili dal flusso: schema, orchestratore e manifesto del plugin."""
import json, os, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Cablaggio(unittest.TestCase):
    def test_schema_espone_le_routine(self):
        import tempfile
        tmp = tempfile.mkdtemp()
        marker = os.path.join(ROOT, "mariana_out", ".audit_pending")
        before = os.path.exists(marker)
        env = dict(os.environ, MARIANA_OUT=tmp)   # il marcatore .audit_pending resta nella cartella temporanea
        out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "run_core.py"), "--schema"],
                             capture_output=True, text=True, cwd=ROOT, check=True, env=env).stdout
        d = json.loads(out)
        self.assertIn("verbalized_sampling", d["payload_template"])
        self.assertIn("goodhart_probe", d["payload_template"])
        self.assertIn("verbalized_sampling_template", d)
        self.assertTrue(os.path.exists(os.path.join(tmp, ".audit_pending")))   # il marcatore va nella cartella indicata
        self.assertEqual(os.path.exists(marker), before)                        # e non nel plugin

    def test_orchestratore_chiama_il_campionamento(self):
        with open(os.path.join(ROOT, "commands", "audit.md"), encoding="utf-8") as fh:
            s = fh.read()
        self.assertIn("verbalized_sampling", s)
        self.assertIn("No hypothesis changes a verdict", s)

    def test_comandi_dichiarati_esistono(self):
        with open(os.path.join(ROOT, ".claude-plugin", "plugin.json"), encoding="utf-8") as fh:
            m = json.load(fh)
        for c in m["commands"]:
            self.assertTrue(os.path.exists(os.path.join(ROOT, c)), c)
        self.assertIn("./commands/campionamento.md", m["commands"])


if __name__ == "__main__":
    unittest.main()


class RefertoCLI(unittest.TestCase):
    def test_exit_codes(self):
        import tempfile
        from mariana.pipeline import discipline
        from tests.test_vocabolario_rigido import payload
        L = json.loads(discipline(payload()).ledger.to_json())
        d = tempfile.mkdtemp()
        lp, mp = os.path.join(d, "l.json"), os.path.join(d, "m.json")
        json.dump(L, open(lp, "w"))
        f = L["findings"][0]
        rc = lambda man: (json.dump(man, open(mp, "w")),
                          subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "run_core.py"), "--referto", lp, mp],
                                         capture_output=True, text=True).returncode)[1]
        self.assertEqual(rc([{"id": "INVENTATO", "presented_as": "defect"}]), 4)
        self.assertEqual(rc([{"id": f["id"], "presented_as": "open", "presented_posta": f["posta"]}]), 0)
