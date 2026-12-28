"""Stesso artifact_id su testi diversi = identità in conflitto, non corsa ripetuta (impronta del testo nel registro)."""
import os, sys, tempfile, unittest
_HERE = os.path.dirname(os.path.abspath(__file__)); PLUGIN = os.path.dirname(_HERE)
sys.path.insert(0, PLUGIN); sys.path.insert(0, os.path.join(PLUGIN, "scripts")); sys.path.insert(0, _HERE)
import run_core  # noqa: E402
from test_external_auditor_recorded import _payload  # noqa: E402

_VARS = ("MARIANA_REGISTRY", "AAE_REGISTRY")


class IdentitaArtefatto(unittest.TestCase):
    def setUp(self):
        self._saved = {k: os.environ.get(k) for k in _VARS}
        self.d = tempfile.mkdtemp()
        for k in _VARS:
            os.environ[k] = os.path.join(self.d, "reg.jsonl")

    def tearDown(self):
        for k, v in self._saved.items():
            os.environ.pop(k, None) if v is None else os.environ.__setitem__(k, v)

    def _run(self, testo):
        p = _payload(); p["artifact_id"] = "bundle:relazione"; p["source_text"] = testo
        return [f for f in run_core.run(p, self.d).ledger.flags if "GIÀ ESEGUITO" in f or "IDENTITÀ" in f]

    def test_ripetuta_e_conflitto(self):
        self.assertEqual(self._run("testo A ev"), [])
        self.assertTrue(self._run("testo A ev")[0].startswith("CORE GIÀ ESEGUITO 1"))
        f = self._run("testo B ev")
        self.assertTrue(any(x.startswith("IDENTITÀ IN CONFLITTO") for x in f))
        self.assertTrue(any(x.startswith("CORE GIÀ ESEGUITO") for x in f) is False)


if __name__ == "__main__":
    unittest.main()
