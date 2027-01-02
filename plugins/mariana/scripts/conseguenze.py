#!/usr/bin/env python3
"""P5 — propagatore deterministico delle conseguenze di un rilievo numerico (rendiconto degli enti, d.lgs. 118/2011).

  conseguenze.py TABELLA.json X p t [--origine O] [--parte corrente|capitale] [-o esito.json]
  conseguenze.py TABELLA.json --verifica          # solo lo stato delle identita' (regge/rotta/non_valutabile)

TABELLA: {codice: valore} (o {codice: {"valore": ...}}) con i codici di mariana.conseguenze.ETICHETTE, estratti da
due trascrizioni indipendenti concordi. Nessun modello. Taratura dichiarata (CHANGELOG, banco B 02/01/2027): zero
errori silenziosi quando decide su errori che rompono le identita'; NON vede errori compensativi o nati a monte non
stampati (strato C: 60% di errori silenziosi); senza origine si astiene spesso. Un LLM con lo stesso schema l'ha
pareggiato o superato: usare P5 come controllo verificabile, non come giudizio."""
import argparse, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from mariana.conseguenze import analizza, verifica  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("tabella"); ap.add_argument("x", nargs="?"); ap.add_argument("p", nargs="?"); ap.add_argument("t", nargs="?")
    ap.add_argument("--origine"); ap.add_argument("--parte"); ap.add_argument("--verifica", action="store_true")
    ap.add_argument("-o", "--out")
    a = ap.parse_args(argv)
    T = json.load(open(a.tabella))
    T = {k: (v["valore"] if isinstance(v, dict) else v) for k, v in T.items()}
    if a.verifica:
        r = verifica(T)
    else:
        if not (a.x and a.p and a.t):
            ap.error("servono X p t (oppure --verifica)")
        r = analizza(T, a.x, a.p, a.t, a.origine, a.parte)
    s = json.dumps(r, indent=1, ensure_ascii=False, default=str)
    open(a.out, "w").write(s) if a.out else print(s)


if __name__ == "__main__":
    main()
