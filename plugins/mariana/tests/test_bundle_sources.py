"""
test_bundle_sources.py — folding many documents into one audit artifact (round 22).

Pins:
  1. the bundle names each document with a stable id and lists those ids as evidence_base,
     both in a machine-readable comment and returned to the caller;
  2. duplicate ids are disambiguated (no silent collision);
  3. every document's text is present VERBATIM inside its delimited section (so a quote in
     accusation.evidence stays a verbatim substring of source_text — the grounding gate holds);
  4. the CLI writes the artifact and reads .txt/.md from disk.
"""
import os
import sys
import tempfile
import unittest

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_HERE, "..", "scripts"))

import bundle_sources as bs  # noqa: E402


class TestMakeBundle(unittest.TestCase):
    def test_manifest_ids_and_evidence_base(self):
        md, ids = bs.make_bundle([
            ("bilancio 2025", "bil.pdf", "Totale attivo 2.888.169"),
            ("visura 2026", "vis.pdf", "conferimento 29/05/2024 ALI.GA"),
        ])
        self.assertEqual(ids, ["bilancio_2025", "visura_2026"])
        self.assertIn("<!-- evidence_base: bilancio_2025, visura_2026 -->", md)
        self.assertIn("| `bilancio_2025` |", md)

    def test_text_is_verbatim_inside_sections(self):
        q = "esigibili oltre l'esercizio successivo 1.587.309"
        md, _ = bs.make_bundle([("bilancio", "b.txt", f"...\n{q}\n...")])
        self.assertIn(q, md)                      # grounding gate will still find the quote
        self.assertIn("INIZIO DOCUMENTO [bilancio]", md)
        self.assertIn("FINE DOCUMENTO [bilancio]", md)

    def test_bundle_emits_stable_artifact_id(self):
        md1, _ = bs.make_bundle([("bilancio 2025", "b.pdf", "X"), ("visura 2026", "v.pdf", "Y")])
        md2, _ = bs.make_bundle([("visura 2026", "v.pdf", "Y2"), ("bilancio 2025", "b.pdf", "X2")])
        # same set of document ids -> same artifact_id regardless of order or text
        import re
        aid = lambda m: re.search(r"artifact_id: (\S+)", m).group(1)
        self.assertEqual(aid(md1), aid(md2))
        self.assertEqual(aid(md1), "bundle:bilancio_2025+visura_2026")

    def test_duplicate_ids_disambiguated(self):
        _, ids = bs.make_bundle([("doc", "a.txt", "x"), ("doc", "b.txt", "y")])
        self.assertEqual(ids, ["doc", "doc_2"])

    def test_sanitize_id(self):
        self.assertEqual(bs._sanitize_id("Bilancio 31/12/2025"), "bilancio_31_12_2025")
        self.assertEqual(bs._sanitize_id("!!!"), "doc")


class TestExtractAndCli(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()

    def _w(self, name, text):
        p = os.path.join(self.tmp, name)
        with open(p, "w", encoding="utf-8") as fh:
            fh.write(text)
        return p

    def test_extract_text_file(self):
        p = self._w("a.md", "# titolo\ncorpo")
        self.assertEqual(bs.extract_text(p), "# titolo\ncorpo")

    def test_cli_writes_bundle(self):
        a = self._w("uno.txt", "prezzo 250000")
        b = self._w("due.txt", "condizione sospensiva mutuo 200000")
        out = os.path.join(self.tmp, "audit_input.md")
        rc = bs.main(["-o", out, a, b])
        self.assertEqual(rc, 0)
        content = open(out, encoding="utf-8").read()
        self.assertIn("prezzo 250000", content)
        self.assertIn("condizione sospensiva mutuo 200000", content)
        self.assertIn("evidence_base: uno, due", content)

    def test_cli_explicit_ids(self):
        a = self._w("x.txt", "documento A")  # R4: una sola lettera e' "quasi assente"
        b = self._w("y.txt", "documento B")
        out = os.path.join(self.tmp, "o.md")
        bs.main(["-o", out, "--id", "bilancio_2025=" + a, "--id", "visura_2026=" + b])
        content = open(out, encoding="utf-8").read()
        self.assertIn("evidence_base: bilancio_2025, visura_2026", content)


if __name__ == "__main__":
    unittest.main()


class TestLeggibilita(unittest.TestCase):
    """R4: il fascicolo non accetta in silenzio un testo estratto illeggibile."""
    GUASTO = ('!"   #$  %  &&& $ %  $\'  (( (  )( (\n' * 40)          # font senza mappa Unicode
    PROSA = "Il dirigente determina di aggiornare i valori unitari delle aree. " * 10
    TABELLA = "\n".join(f"Zona {c} | € 2.{i}50,00 | 1,3 | € 3.{i}00,00" for i, c in enumerate("BCDER"))

    GUASTO_LETTERE = ("ÀÁÂ ÃÄÅÆ ÇÈÉÊ ËÌÍÎÏ ÐÑÒÓ ÔÕÖ ×ØÙÚ ÛÜÝÞ ßàá âãäå æçèé êëìí îïðñ "
                      "rstuvwxysv z{|}~u qrstu vwxyz {|}~ ") * 20                 # caso Corte dei conti, R4.1

    def test_testo_guasto_fatto_di_lettere_illeggibile(self):
        stato, motivo = bs.leggibilita(self.GUASTO_LETTERE)
        self.assertEqual(stato, "illeggibile")
        self.assertIn("funzionali", motivo)

    def test_alfabeto_non_latino_solo_sospetto(self):
        greco = "Ο διευθυντής αποφασίζει να ενημερώσει τις τιμές των περιοχών για το έτος. " * 10
        self.assertEqual(bs.leggibilita(greco)[0], "sospetto")

    def test_testo_guasto_illeggibile(self):
        self.assertEqual(bs.leggibilita(self.GUASTO)[0], "illeggibile")

    def test_scansione_vuota_illeggibile(self):
        self.assertEqual(bs.leggibilita("\n\x0c\n")[0], "illeggibile")
        self.assertEqual(bs.leggibilita("\n1\n\x0c2\n")[0], "illeggibile")   # solo numeri di pagina

    def test_testo_corto_con_parole_ok(self):
        self.assertEqual(bs.leggibilita("prezzo 250000")[0], "ok")

    def test_prosa_e_tabella_ok(self):
        self.assertEqual(bs.leggibilita(self.PROSA), ("ok", ""))
        self.assertEqual(bs.leggibilita(self.TABELLA)[0], "ok")

    def test_csv_solo_numerico_non_bloccato(self):
        csv = "\n".join(f"{i},{i * 3.5:.2f},{i * 7}" for i in range(100))
        self.assertEqual(bs.leggibilita(csv)[0], "ok")

    def test_legatura_solo_sospetto(self):
        stato, motivo = bs.leggibilita(self.PROSA + " Lungomare G. Di Vi1orio")
        self.assertEqual(stato, "sospetto")
        self.assertIn("i1o", motivo)

    def test_manifesto_dichiara_stato(self):
        md, _ = bs.make_bundle([("a", "a.txt", self.PROSA), ("b", "b.txt", self.GUASTO)])
        self.assertIn("| leggibilità |", md)
        self.assertIn("ILLEGGIBILE:", md)

    def _cli(self, extra):
        d = tempfile.mkdtemp()
        p1, p2, out = (os.path.join(d, n) for n in ("ok.txt", "guasto.txt", "out.md"))
        open(p1, "w", encoding="utf-8").write(self.PROSA)
        open(p2, "w", encoding="utf-8").write(self.GUASTO)
        import contextlib, io
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            rc = bs.main(["-o", out, p1, p2] + extra)
        return rc, os.path.exists(out)

    def test_cli_blocca_illeggibili(self):
        self.assertEqual(self._cli([]), (3, False))

    def test_cli_consente_dichiarando(self):
        self.assertEqual(self._cli(["--consenti-illeggibili"]), (0, True))


if __name__ == "__main__":
    unittest.main()
