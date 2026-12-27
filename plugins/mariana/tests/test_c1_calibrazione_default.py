import os, unittest
from mariana.type1_calibration import latest_calibration, cite
STORE=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),"benchmarks","type1_calibration","_calibration.jsonl")
class TestC1(unittest.TestCase):
    def test_identita_calibrata(self):
        c=latest_calibration("anthropic:claude-opus-5-5",STORE)
        self.assertIsNotNone(c); self.assertEqual(c["battery_id"],"general-v3")
        self.assertNotIn("NOT CALIBRATED",cite(c).upper())
    def test_identita_sconosciuta(self):
        self.assertIn("NOT CALIBRATED",cite(latest_calibration("ignota:modello",STORE)).upper())
if __name__=='__main__': unittest.main()
