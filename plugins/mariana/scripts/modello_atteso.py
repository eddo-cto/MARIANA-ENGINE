#!/usr/bin/env python3
"""P4 — esiti del modello atteso da due estrazioni indipendenti degli input.

  modello_atteso.py CATALOGO ESTRAZIONE_A.json ESTRAZIONE_B.json FASCICOLO.md -o esiti.json
  modello_atteso.py CATALOGO --prompt           # stampa la lista degli input da far estrarre (per il prompt)

CATALOGO: nome in mariana/catalogo (es. rendiconto_comuni_2022) o percorso. Deterministico."""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mariana import modello_atteso as M  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("catalogo")
    ap.add_argument("est_a", nargs="?")
    ap.add_argument("est_b", nargs="?")
    ap.add_argument("fascicolo", nargs="?")
    ap.add_argument("-o", "--out")
    ap.add_argument("--prompt", action="store_true")
    a = ap.parse_args(argv)
    cat = M.carica(a.catalogo)
    if a.prompt:
        print(json.dumps({"input_numerici": cat["input"],
                          "dichiarazioni": {c["id"]: c["domanda"] for c in cat["controlli"] if c["classe"] == "dichiarazione"}},
                         ensure_ascii=False, indent=1))
        return 0
    load = lambda p: json.load(open(p, encoding="utf-8"))
    r = M.valuta(cat, load(a.est_a), load(a.est_b), open(a.fascicolo, encoding="utf-8").read())
    json.dump(r, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    from collections import Counter
    print(dict(Counter(e["esito"] for e in r["esiti"])))
    return 0


if __name__ == "__main__":
    sys.exit(main())
