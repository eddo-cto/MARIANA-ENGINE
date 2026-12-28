"""
stillicidio_fonti.py — porta a soglia sulla dipendenza tra fonti (lotto rankI, sperimentale).

Idea (dallo stillicidio causale, docs/STILLICIDIO.md): la prova che due fonti derivano dalla stessa origine non arriva
da un solo indizio ma si ACCUMULA a gocce. Ogni indizio condiviso è una goccia con un peso; quando la somma supera una
soglia fissata, la coppia "cade" nella stessa origine. Le gocce sono indizi di copia noti in letteratura (truth discovery:
condividere lo stesso errore è un indizio forte, condividere un valore vero è debole):

  g1  stesso valore numerico scritto nello STESSO formato (es. "1,3 miliardi")        peso 1 ciascuno, massimo 2
  g2  stesso valore DEVIANTE (diverso da quello della maggioranza delle origini)        peso 3 ciascuno
  g3  somiglianza testuale (Jaccard sui 5-grammi di caratteri) >= 0,30 / >= 0,15     peso 2 / 1
  g4  almeno 3 parole rare in comune (presenti in al massimo 2 fonti dell'insieme)   peso 1

Soglia: TAU = 3. Le fonti sopra soglia formano componenti connesse = origini stimate.
Pesi e soglia sono FISSATI prima di qualsiasi dato (pre-registrazione rankI) e non vanno ritarati sul gold di prova.
ESITO rankI: da sola F1 0,51 (55 falsi su 75 dovuti a g1); come verifica del propagatore H2 non raggiunta di poco, ma
stabilità tra corse da kappa 0,57 a 0,70. Esplorativo: senza g1 è un rivelatore di copie ad alta precisione (0,82-0,88), da
confermare su un gold nuovo. Pesi e soglia NON vengono ritoccati qui.
Il modulo non entra nei verdetti: serve a verificare, in modo deterministico, le dichiarazioni di origine comune fatte da
un ruolo LLM (il propagatore come analista delle perifrasi).
"""
from __future__ import annotations

import re
from collections import Counter

TAU = 3
PESI = {"g1": 1, "g1_max": 2, "g2": 3, "g3_alto": 2, "g3_basso": 1, "g4": 1}
SOGLIE_G3 = (0.30, 0.15)
_NUM = re.compile(r"\d[\d.,]*\d|\d")


def _norm(t: str) -> str:
    return " ".join(str(t or "").lower().split())


def _shingle(t: str, k: int = 5) -> set:
    t = _norm(t)
    return {t[i:i + k] for i in range(max(0, len(t) - k + 1))}


def _jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a and b else 0.0


def _valore(lit: str) -> float | None:
    x = lit.rstrip(".,")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", x):
        x = x.replace(".", "").replace(",", ".")
    elif "," in x and "." not in x:
        x = x.replace(",", ".")
    else:
        x = x.replace(",", "")
    try:
        return float(x)
    except ValueError:
        return None


def _parole(t: str) -> set:
    return {w for w in re.findall(r"[a-zàèéìòù]{6,}", _norm(t))}


def gocce(testi: dict) -> dict:
    """Per ogni coppia (a, b) con a < b: dict delle gocce e somma. `testi`: {id_fonte: testo}."""
    ids = sorted(testi)
    lits = {i: [m.group(0) for m in _NUM.finditer(testi[i])] for i in ids}
    vals = {i: {v for v in (_valore(x) for x in lits[i]) if v is not None} for i in ids}
    sh = {i: _shingle(testi[i]) for i in ids}
    pw = {i: _parole(testi[i]) for i in ids}
    freq = Counter(w for i in ids for w in pw[i])
    rare = {i: {w for w in pw[i] if freq[w] <= 2} for i in ids}
    cnt_val = Counter(v for i in ids for v in vals[i])
    maggioranza = {v for v, c in cnt_val.items() if c >= max(2, (len(ids) + 1) // 2)}
    out = {}
    for x in range(len(ids)):
        for y in range(x + 1, len(ids)):
            a, b = ids[x], ids[y]
            g = {}
            stessi_lit = set(lits[a]) & set(lits[b])
            g["g1"] = min(PESI["g1_max"], PESI["g1"] * len(stessi_lit))
            comuni = vals[a] & vals[b]
            devianti = {v for v in comuni if maggioranza and v not in maggioranza and cnt_val[v] <= 2}
            g["g2"] = PESI["g2"] * len(devianti)
            j = _jaccard(sh[a], sh[b])
            g["g3"] = PESI["g3_alto"] if j >= SOGLIE_G3[0] else (PESI["g3_basso"] if j >= SOGLIE_G3[1] else 0)
            g["g4"] = PESI["g4"] if len(rare[a] & rare[b]) >= 3 else 0
            g["somma"] = g["g1"] + g["g2"] + g["g3"] + g["g4"]
            g["jaccard"] = round(j, 3)
            out[(a, b)] = g
    return out


def origini(testi: dict, tau: int = TAU) -> list[set]:
    """Componenti connesse delle coppie con somma >= tau: le origini stimate."""
    ids = sorted(testi)
    padre = {i: i for i in ids}

    def trova(i):
        while padre[i] != i:
            padre[i] = padre[padre[i]]
            i = padre[i]
        return i
    for (a, b), g in gocce(testi).items():
        if g["somma"] >= tau:
            padre[trova(a)] = trova(b)
    gruppi: dict = {}
    for i in ids:
        gruppi.setdefault(trova(i), set()).add(i)
    return sorted(gruppi.values(), key=lambda s: sorted(s))


def verifica_dichiarazione(testi: dict, a: str, b: str, tau: int = TAU) -> tuple[bool, dict]:
    """Una dichiarazione 'a e b hanno la stessa origine' è VERIFICATA se le gocce della coppia raggiungono la soglia."""
    k = (a, b) if a < b else (b, a)
    g = gocce(testi)[k]
    return g["somma"] >= tau, g


def somma_senza_valori(g: dict) -> int:
    """Lotto rankI2: la somma delle gocce senza g1 (valori condivisi nello stesso formato), che in rankI ha prodotto
    55 dei 75 falsi 'stessa origine'. Regola congelata prima del gold rankI2."""
    return g["somma"] - g["g1"]


SOGLIA_COPIA = 1   # rankI2: una coppia è "copia verificata" se somma_senza_valori >= 1


def copia_verificata(testi: dict, a: str, b: str) -> tuple[bool, dict]:
    """Etichetta a due livelli: True = copia verificata (indizi testuali o errore condiviso, esclusi i soli valori);
    False = origine comune al più ipotizzata."""
    k = (a, b) if a < b else (b, a)
    g = gocce(testi)[k]
    return somma_senza_valori(g) >= SOGLIA_COPIA, g
