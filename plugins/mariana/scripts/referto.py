#!/usr/bin/env python3
"""Genera il referto scritto di Mariana dal ledger.

    python3 scripts/referto.py LEDGER.json -o referto.html [--governor gov.txt] [--pdf] [--pubblico]

Il referto è deterministico: stesso ledger, stesso referto. --pdf usa Chrome headless se presente.
Per un caso riservato il file resta privato: non va pubblicato né messo nel repository.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mariana.referto import genera_html  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ledger")
    ap.add_argument("-o", "--out", required=True)
    ap.add_argument("--governor", default="")
    ap.add_argument("--titolo", default=None)
    ap.add_argument("--pdf", action="store_true")
    ap.add_argument("--indicatori", default=None, help="esiti del modello atteso (P4), da scripts/modello_atteso.py")
    ap.add_argument("--pubblico", action="store_true", help="non stampa la dicitura RISERVATO")
    a = ap.parse_args()
    ledger = json.load(open(a.ledger, encoding="utf-8"))
    gov = open(a.governor, encoding="utf-8").read() if a.governor else ""
    ind = json.load(open(a.indicatori, encoding="utf-8")) if a.indicatori else None
    h = genera_html(ledger, governor=gov, titolo=a.titolo, riservato=not a.pubblico, indicatori=ind)
    open(a.out, "w", encoding="utf-8").write(h)
    print("referto:", a.out)
    if a.pdf:
        chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
        if not chrome:
            print("PDF non generato: Chrome non trovato", file=sys.stderr)
            return
        pdf = os.path.splitext(a.out)[0] + ".pdf"
        subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                        f"--print-to-pdf={pdf}", "file://" + os.path.abspath(a.out)],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("pdf:", pdf)


if __name__ == "__main__":
    main()
