"""Mariana — P4: modello atteso del documento con indicatori sull'ente (deterministico, nessun modello).

Due domande diverse, tenute separate: i ruoli cercano difetti DEL DOCUMENTO; il modello atteso dice che cosa il
documento rivela SULL'ENTE (rischio finanziario, dichiarazioni dovute). Gli esiti non entrano nei quadranti dei
difetti e non toccano nessun verdetto: formano una sezione propria del referto.

Ingresso: un catalogo (mariana/catalogo/*.json, ogni voce con la sua fonte pubblica) e due estrazioni indipendenti
degli input, ciascuno {valore, pagina, citazione}; per le dichiarazioni {dichiarato, pagina, citazione}.
Un input numerico è usato solo se (a) le due estrazioni danno lo stesso numero e (b) il numero compare nel testo.
Classi:
  soglia        soglia ufficiale della fonte: 'superata' o 'rispettata' (mai oltre la fonte);
  indicatore    nessuna soglia ufficiale: il valore va 'da_valutare' al professionista, il codice non condanna;
  dichiarazione la risposta della relazione alla domanda del questionario: 'conforme' o 'difforme' rispetto alla
                risposta attesa, 'non_sciolta' (es. "sono/non sono"), 'assente'.
Ogni esito che il codice non può calcolare è 'non_calcolabile' con il motivo (mai un default silenzioso)."""
from __future__ import annotations

import ast
import json
import operator
import os

from .proposizione import numero
from .prove import numeri_testo

CATALOGHI = os.path.join(os.path.dirname(__file__), "catalogo")
_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
_CMP = {">": operator.gt, "<": operator.lt, ">=": operator.ge, "<=": operator.le}
DICHIARAZIONI = ("si", "no", "non_sciolto", "assente")


def carica(nome_o_percorso: str) -> dict:
    p = nome_o_percorso if os.path.exists(nome_o_percorso) else os.path.join(CATALOGHI, nome_o_percorso + ".json")
    with open(p, encoding="utf-8") as fh:
        cat = json.load(fh)
    for c in cat["controlli"]:
        if c["fonte"] not in cat["fonti"]:
            raise ValueError(f"{c['id']}: fonte {c['fonte']} non dichiarata")
        if c["classe"] == "soglia" and (c.get("op") not in _CMP or c.get("soglia") is None):
            raise ValueError(f"{c['id']}: una soglia richiede op e soglia")
        if c["classe"] == "dichiarazione" and c.get("atteso") not in ("si", "no"):
            raise ValueError(f"{c['id']}: una dichiarazione richiede la risposta attesa (si/no)")
        if c["classe"] == "indicatore" and c.get("soglia") is not None:
            raise ValueError(f"{c['id']}: un indicatore senza fonte di soglia non può avere soglia")
        for n in _nomi(c.get("formula", "")):
            if n not in cat["input"]:
                raise ValueError(f"{c['id']}: input {n} non dichiarato")
    return cat


def _nomi(formula: str) -> list:
    if not formula:
        return []
    return [n.id for n in ast.walk(ast.parse(formula, mode="eval")) if isinstance(n, ast.Name) and n.id != "somma"]


def _calc(node, env):
    if isinstance(node, ast.Expression):
        return _calc(node.body, env)
    if isinstance(node, ast.Name):
        v = env[node.id]
        if isinstance(v, list):
            raise ValueError(f"{node.id} è una lista: usare somma({node.id})")
        return v
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "somma" and len(node.args) == 1 \
            and isinstance(node.args[0], ast.Name):
        v = env[node.args[0].id]
        return float(sum(v if isinstance(v, list) else [v]))
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_calc(node.left, env), _calc(node.right, env))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_calc(node.operand, env)
    raise ValueError("formula non aritmetica")


def concilia_input(cat: dict, est_a: dict, est_b: dict, source_text: str) -> tuple[dict, dict]:
    """(valori usabili, motivi di scarto). Un numero entra solo se le due estrazioni concordano e compare nel testo."""
    nums = numeri_testo(source_text)
    usati, scarti = {}, {}
    def leggi(v):
        if isinstance(v, list):
            xs = [numero(x) for x in v]
            return None if not xs or any(x is None for x in xs) else xs
        return numero(v)
    for k in cat["input"]:
        a, b = (est_a.get(k) or {}), (est_b.get(k) or {})
        va, vb = leggi(a.get("valore")), leggi(b.get("valore"))
        if va is None and vb is None:
            scarti[k] = "assente in entrambe le estrazioni"
        elif va is None or vb is None or va != vb:
            scarti[k] = f"estrazioni discordi ({a.get('valore')!r} / {b.get('valore')!r})"
        elif any(round(abs(x), 9) not in nums for x in (va if isinstance(va, list) else [va])):
            scarti[k] = f"un valore di {a.get('valore')!r} non compare nel testo"
        else:
            usati[k] = {"valore": va, "pagina": a.get("pagina"), "citazione": a.get("citazione")}
    return usati, scarti


def _dichiarazione(c, est_a, est_b):
    a, b = (est_a.get(c["id"]) or {}), (est_b.get(c["id"]) or {})
    da, db = a.get("dichiarato"), b.get("dichiarato")
    if da not in DICHIARAZIONI or db not in DICHIARAZIONI:
        return "non_calcolabile", f"estrazione non valida ({da!r} / {db!r})", a
    if da != db:
        return "non_calcolabile", f"estrazioni discordi ({da} / {db})", a
    if da in ("si", "no"):
        esito = "conforme" if da == c["atteso"] else "difforme"
        return esito, f"la relazione risponde '{da}' (atteso '{c['atteso']}')", a
    return ("non_sciolta" if da == "non_sciolto" else "assente"), \
        ("la relazione lascia la risposta non sciolta" if da == "non_sciolto" else "la relazione non risponde"), a


def valuta(cat: dict, est_a: dict, est_b: dict, source_text: str) -> dict:
    usati, scarti = concilia_input(cat, est_a, est_b, source_text)
    esiti = []
    for c in cat["controlli"]:
        base = {"id": c["id"], "classe": c["classe"], "fonte": cat["fonti"][c["fonte"]], "domanda": c["domanda"]}
        if c["classe"] == "dichiarazione":
            esito, motivo, a = _dichiarazione(c, est_a, est_b)
            esiti.append({**base, "esito": esito, "motivo": motivo, "pagina": a.get("pagina"),
                          "citazione": a.get("citazione")})
            continue
        nomi = _nomi(c["formula"])
        mancano = [n for n in nomi if n not in usati]
        if mancano:
            esiti.append({**base, "esito": "non_calcolabile",
                          "motivo": "; ".join(f"{n}: {scarti.get(n, 'assente')}" for n in mancano)})
            continue
        try:
            v = _calc(ast.parse(c["formula"], mode="eval"), {n: usati[n]["valore"] for n in nomi})
        except ZeroDivisionError:
            esiti.append({**base, "esito": "non_calcolabile", "motivo": "divisione per zero"})
            continue
        r = {**base, "valore": round(v, 2), "unita": c.get("unita", ""),
             "input": {n: usati[n] for n in nomi}}
        if c["classe"] == "soglia":
            sup = _CMP[c["op"]](v, c["soglia"])
            r.update(esito="superata" if sup else "rispettata", soglia=f"{c['op']} {c['soglia']}{c.get('unita', '')}",
                     motivo=("valore deficitario secondo la fonte" if sup else "entro la soglia della fonte"))
        else:
            r.update(esito="da_valutare", motivo="nessuna soglia ufficiale: valutazione del professionista")
        esiti.append(r)
    return {"catalogo": cat["id"], "versione": cat.get("versione"), "esiti": esiti, "input_scartati": scarti}
