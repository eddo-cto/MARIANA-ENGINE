"""Mariana — lotto 2C: verifiche deterministiche di prove che non sono citazioni lunghe.

S1 `verifica_esecuzione`: una prova di base `execution` del tipo "espressione = valore" viene ricalcolata dal core
   (solo numeri, + - * / e parentesi, valutati senza eval) e ancorata ai numeri del testo.
S2 `citazione_breve_ok`: una citazione letterale di 12-29 caratteri e' accettata se contiene una cifra e compare una
   sola volta nel testo.
Stato: in valutazione (calibrazioni/PREREG_lotto2C.md). Il core le usa solo se il registro le dichiara adottate."""
from __future__ import annotations

import ast
import operator
import re

from .grounding import normalize

_OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
_NUM_RE = re.compile(r"\d[\d.,]*\d|\d")


def _calc(node):
    if isinstance(node, ast.Expression):
        return _calc(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _OPS[type(node.op)](_calc(node.left), _calc(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _calc(node.operand)
        return -v if isinstance(node.op, ast.USub) else v
    raise ValueError("non aritmetica")


def numeri_testo(text: str) -> set:
    """Valori numerici del testo, con entrambe le letture dove il formato è ambiguo (1.200 = 1200 oppure 1,2)."""
    out = set()
    for tok in _NUM_RE.findall(text or ""):
        cands = []
        if "," in tok and "." in tok:
            cands.append(tok.replace(".", "").replace(",", "."))      # 1.200,50
            cands.append(tok.replace(",", ""))                         # 1,200.50
        elif "," in tok:
            cands.append(tok.replace(",", "."))                       # 8,50
            cands.append(tok.replace(",", ""))                        # 1,200
        elif tok.count(".") > 1 or re.fullmatch(r"\d{1,3}(\.\d{3})+", tok):
            cands.append(tok.replace(".", ""))                        # 1.200 / 1.200.000
            if tok.count(".") == 1:
                cands.append(tok)                                     # 1.200 = 1,2 in notazione inglese
        else:
            cands.append(tok)
        for c in cands:
            try:
                out.add(round(float(c), 9))
            except ValueError:
                pass
    return out


_EXPR_RE = re.compile(r"([0-9(][0-9.\s+\-*/()eE]*[0-9)])\s*=\s*(-?\d+(?:\.\d+)?)")


def verifica_esecuzione(evidence: str, source: str, *, tutti_gli_operandi: bool = False):
    """(esito, dettaglio). esito True se almeno un'espressione 'a op b ... = v' si ricalcola uguale a v (entro
    l'arrotondamento delle cifre scritte) e i suoi operandi sono ancorati al testo: almeno uno (regola S1 pre-registrata)
    oppure tutti (variante stretta)."""
    src_nums = numeri_testo(source)
    for m in _EXPR_RE.finditer(evidence or ""):
        expr, val = m.group(1).strip(), m.group(2)
        if not re.search(r"[+\-*/]", expr.lstrip("-")):
            continue
        try:
            got = _calc(ast.parse(expr, mode="eval"))
        except (ValueError, SyntaxError, ZeroDivisionError):
            continue
        dec = len(val.split(".")[1]) if "." in val else 0
        if abs(got - float(val)) > 0.5 * 10 ** (-dec) + 1e-9:
            continue
        ops = [float(x) for x in re.findall(r"\d+(?:\.\d+)?(?:[eE][+\-]?\d+)?", expr)]
        anchored = [round(o, 9) in src_nums for o in ops]
        if (all(anchored) if tutti_gli_operandi else any(anchored)):
            return True, f"ricalcolato: {expr} = {val}; operandi ancorati {sum(anchored)}/{len(ops)}"
    return False, "nessuna espressione aritmetica ricalcolabile e ancorata"


def citazione_breve_ok(quote: str, source: str, *, minimo: int = 12, massimo: int = 30) -> bool:
    q, s = normalize(quote), normalize(source)
    return minimo <= len(q) < massimo and bool(re.search(r"\d", q)) and s.count(q) == 1


# ---------------- lotto 2D ----------------
COSTANTI = {7.0, 8.0, 12.0, 24.0, 60.0, 100.0, 365.0, 366.0, 1000.0, 1024.0}


def _frasi_numeri(source: str) -> list:
    return [numeri_testo(fr) for fr in re.split(r"(?<=[.;:!?])\s+|\n+", source or "") if fr.strip()]


def contraddizione_ancorata(evidence: str, source: str):
    """S1': (esito, dettaglio). Vero solo se un'espressione ricalcolata Y, con operandi tutti nel testo o costanti,
    contraddice un valore X dichiarato nella prova, letterale nel testo e nella stessa frase di un operando."""
    src_nums = numeri_testo(source)
    frasi = _frasi_numeri(source)
    spans = [(m.start(), m.end()) for m in _EXPR_RE.finditer(evidence or "")]
    fuori = evidence or ""
    for a, b in sorted(spans, reverse=True):
        fuori = fuori[:a] + " " + fuori[b:]
    dichiarati = numeri_testo(fuori)
    for m in _EXPR_RE.finditer(evidence or ""):
        expr, val = m.group(1).strip(), m.group(2)
        if not re.search(r"[+\-*/]", expr.lstrip("-")):
            continue
        try:
            got = _calc(ast.parse(expr, mode="eval"))
        except (ValueError, SyntaxError, ZeroDivisionError):
            continue
        dec = len(val.split(".")[1]) if "." in val else 0
        tol = 0.5 * 10 ** (-dec) + 1e-9
        if abs(got - float(val)) > tol:
            continue
        ops = [round(float(x), 9) for x in re.findall(r"\d+(?:\.\d+)?", expr)]
        if not ops or not all(o in src_nums or o in COSTANTI for o in ops):
            continue
        ancorati = {o for o in ops if o in src_nums}
        for x in dichiarati:
            if x not in src_nums or x in ops or abs(x - float(val)) <= tol or abs(x - got) <= tol:
                continue
            if any(x in fr and (ancorati & fr) for fr in frasi):
                return True, f"il testo dichiara {x:g}, il ricalcolo {expr} = {val}"
    return False, "nessuna contraddizione ricalcolata e ancorata"


def citazione_breve_unica(quote: str, source: str, *, minimo: int = 16, massimo: int = 30) -> bool:
    """S2': 16 <= L < 30 e una sola occorrenza nel testo."""
    q, s = normalize(quote), normalize(source)
    return minimo <= len(q) < massimo and s.count(q) == 1


# ---------------- lotto 2E: prova eseguita strutturata ----------------
def verifica_strutturata(ex: dict, source: str, *, operandi_dalla_citazione: bool = True):
    """(esito, dettaglio). `ex` = {"expression", "result", "contested_quote", "stated_value"} (PREREG_lotto2E.md)."""
    from .grounding import is_grounded
    if not isinstance(ex, dict):
        return False, "campo execution assente o non valido"
    expr, res, quote, stated = (ex.get("expression"), ex.get("result"), ex.get("contested_quote"), ex.get("stated_value"))
    try:
        got = _calc(ast.parse(str(expr), mode="eval"))
        res_f, stated_f = float(res), float(stated)
    except (ValueError, SyntaxError, ZeroDivisionError, TypeError):
        return False, "espressione non aritmetica o valori non numerici"
    sres = str(res)
    dec = len(sres.split(".")[1]) if "." in sres else 0
    tol = 0.5 * 10 ** (-dec) + 1e-9
    if abs(got - res_f) > tol:                                     # (1)
        return False, f"ricalcolo {got:g} diverso dal risultato dichiarato {res}"
    if not is_grounded(str(quote or ""), source):                  # (2)
        return False, "citazione del passo contestato non letterale"
    qn = numeri_testo(str(quote))
    if round(stated_f, 9) not in qn:                               # (3)
        return False, "il valore dichiarato non compare nella citazione"
    src = numeri_testo(source)
    ops = [round(float(x), 9) for x in re.findall(r"\d+(?:\.\d+)?", str(expr))]
    ammessi = (lambda o: o in qn or o in COSTANTI) if operandi_dalla_citazione else (lambda o: o in qn or o in src or o in COSTANTI)
    if not ops or not all(ammessi(o) for o in ops):   # (4) variante 2E-b: operandi dalla citazione o costanti
        return False, "operandi non ancorati al testo"
    if abs(stated_f - got) <= max(tol, 0.5 * 10 ** (-_decimali(stated)) + 1e-9):  # (5)
        return False, "nessuna contraddizione: il ricalcolo coincide con il valore dichiarato"
    return True, f"il testo dichiara {stated_f:g}, il ricalcolo {expr} = {res}"


def _decimali(v) -> int:
    s = str(v)
    return len(s.split(".")[1]) if "." in s else 0
