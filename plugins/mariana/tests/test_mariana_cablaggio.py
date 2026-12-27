"""Le routine corollarie devono essere raggiungibili dal flusso: schema, orchestratore e manifesto del plugin."""
import json, os, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class Cablaggio(unittest.TestCase):
    def test_schema_espone_le_routine(self):
        out = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "run_core.py"), "--schema"],
                             capture_output=True, text=True, cwd=ROOT, check=True).stdout
        d = json.loads(out)
        self.assertIn("verbalized_sampling", d["payload_template"])
        self.assertIn("goodhart_probe", d["payload_template"])
        self.assertIn("verbalized_sampling_template", d)
        try:
            os.remove(os.path.join(ROOT, ".audit_pending"))
        except OSError:
            pass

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
