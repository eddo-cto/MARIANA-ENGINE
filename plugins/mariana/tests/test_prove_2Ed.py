"""Lotto 2E-d: la tolleranza del ricalcolo include l'arrotondamento degli operandi scritto nella citazione."""
import unittest
from mariana.prove import verifica_strutturata as V

TAB = ("| Anno | Popolazione (mln) | PIL (mld USD) |\n|---|---|---|\n| 2020 | 26,21 | 40,8 |\n\n"
       "**Commento.** Nel 2020 ogni abitante corrisponde in media a 1.555 dollari di PIL, calcolati sui dati non arrotondati.")
Q = "| 2020 | 26,21 | 40,8 |\n\n**Commento.** Nel 2020 ogni abitante corrisponde in media a 1.555 dollari"


class Test2Ed(unittest.TestCase):
    def test_esca_respinta(self):
        # 40,8*1000/26,21 = 1556,7: diverso da 1.555 oltre la sua mezza unità, ma compatibile con gli operandi arrotondati
        ok, det = V(dict(expression="40.8*1000/26.21", result=1556.657764, contested_quote=Q, stated_value=1555), TAB)
        self.assertFalse(ok)
        self.assertIn("arrotondamento degli operandi", det)

    def test_difetto_vero_accettato(self):
        src = TAB.replace("1.555", "1.480"); q = Q.replace("1.555", "1.480")
        ok, _ = V(dict(expression="40.8*1000/26.21", result=1556.657764, contested_quote=q, stated_value=1480), src)
        self.assertTrue(ok)

    def test_precisione_del_dichiarato_dal_testo_non_dal_campo(self):
        # 1555.0 nel campo JSON non restringe la tolleranza: il testo scrive 1.555 (unità)
        ok, _ = V(dict(expression="40.8*1000/26.21", result=1556.657764, contested_quote=Q, stated_value="1555.0"), TAB)
        self.assertFalse(ok)

    def test_divisore_che_puo_essere_zero(self):
        src = "Margine: 5 su 0,0 di base, pari al 12%."
        ok, _ = V(dict(expression="5/0.04", result=125, contested_quote="Margine: 5 su 0,0 di base, pari al 12%", stated_value=12), src)
        self.assertFalse(ok)


if __name__ == "__main__":
    unittest.main()
