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


# ---------------- lotto 2E: prova eseguita strutturata (rafforzata dopo l'audit del codice, 2E-c) ----------------
import math as _math

_DATA_RE = re.compile(r"\b\d{1,2}[/.\-]\d{1,2}[/.\-]\d{2,4}\b")
_TOK_RE = re.compile(r"(?<![\w.,])-?\d+(?:[.,]\d+)*(?![\w])")
_MAX_EXPR = 200


_EN_IND = [re.compile(r"(?<![\d.,])\d{1,3}(?:,\d{3}){2,}(?![\d,])"), re.compile(r"(?<![\d.,])\d{1,3}(?:,\d{3})+\.\d+(?![\d.,])"),
           re.compile(r"(?<![\d.,])\d+\.\d{1,2}(?![\d.,])")]
_IT_IND = [re.compile(r"(?<![\d.,])\d{1,3}(?:\.\d{3}){2,}(?![\d.])"), re.compile(r"(?<![\d.,])\d{1,3}(?:\.\d{3})+,\d+(?![\d.,])"),
           re.compile(r"(?<![\d.,])\d+,\d{1,2}(?![\d.,])")]


def convenzione_numeri(source: str) -> str:
    """'en' solo se il documento ha indizi esclusivamente inglesi; altrimenti 'it' (comportamento storico). Lotto 2E-e."""
    t = _DATA_RE.sub(" ", source or "")
    en = sum(len(r.findall(t)) for r in _EN_IND)
    it = sum(len(r.findall(t)) for r in _IT_IND)
    return "en" if en > 0 and it == 0 else "it"


def _leggi_token(body: str, convenzione: str):
    """(valore, decimali) o None, secondo la convenzione."""
    if convenzione == "en":
        if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", body) or re.fullmatch(r"\d+(\.\d+)?", body):
            dec = len(body.split(".")[1]) if "." in body else 0
            return float(body.replace(",", "")), dec
        return None
    if re.fullmatch(r"\d{1,3}(\.\d{3})+(,\d+)?", body) or re.fullmatch(r"\d+(,\d+)?", body):
        return float(body.replace(".", "").replace(",", ".")), (len(body.split(",")[1]) if "," in body else 0)
    if re.fullmatch(r"\d+\.\d+", body) and not re.fullmatch(r"\d{1,3}\.\d{3}", body):
        return float(body), len(body.split(".")[1])
    return None


_CELLA_NEG = re.compile(r"(?<=\| )\((\d[\d.,]*)\)(?= \|)")


def _negativi_contabili(text: str) -> str:
    """2E-f: dentro le righe di tabella (che cominciano con '|') una cella '(6,983)' vale -6,983; altrove nulla cambia."""
    return "\n".join(_CELLA_NEG.sub(lambda m: "-" + m.group(1), r) if r.lstrip().startswith("|") else r
                     for r in (text or "").split("\n"))


def numeri_stretti(text: str, convenzione: str = "it") -> list:
    """Una sola lettura per numero. Convenzione italiana (predefinita): '.' separa le migliaia solo davanti a gruppi di
    3 cifre, ',' è il decimale; convenzione inglese (2E-e, se il documento la usa in modo esclusivo): l'inverso.
    Il segno meno è conservato; le date sono escluse; un numero attaccato a lettere non è letto; forme ambigue scartate.
    Nelle righe di tabella una cella tra parentesi è un negativo contabile (2E-f)."""
    t = _DATA_RE.sub(" ", _negativi_contabili(text))
    out = []
    for tok in _TOK_RE.findall(t):
        neg = tok.startswith("-")
        r = _leggi_token(tok[1:] if neg else tok, convenzione)
        if r is None:
            continue
        out.append(round(-r[0] if neg else r[0], 9))
    return out


def _operandi_ast(node) -> list:
    if isinstance(node, ast.Expression):
        return _operandi_ast(node.body)
    if isinstance(node, ast.Constant):
        if isinstance(node.value, bool) or not isinstance(node.value, (int, float)) or not _math.isfinite(node.value):
            raise ValueError("letterale non ammesso")
        return [float(node.value)]
    if isinstance(node, ast.BinOp) and type(node.op) in _OPS:
        return _operandi_ast(node.left) + _operandi_ast(node.right)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        vals = _operandi_ast(node.operand)
        return [-v for v in vals] if isinstance(node.op, ast.USub) and len(vals) == 1 else vals
    raise ValueError("non aritmetica")


def _valore(v):
    """Numero finito da un campo dichiarato; niente bool, nan, inf, notazione esponenziale."""
    if isinstance(v, bool) or v is None:
        raise ValueError
    s = str(v).strip()
    if not re.fullmatch(r"-?\d+(\.\d+)?", s):
        raise ValueError
    f = float(s)
    if not _math.isfinite(f):
        raise ValueError
    return f, (len(s.split(".")[1]) if "." in s else 0)


def verifica_strutturata(ex: dict, source: str):
    """(esito, dettaglio). `ex` = {"expression", "result", "contested_quote", "stated_value"}.
    Vero solo se: espressione aritmetica pura (letterali numerici semplici, + - * /, <= 200 caratteri) che si ricalcola
    uguale a `result`; citazione letterale; `stated_value` letto (una sola lettura) nella citazione; ogni operando
    nella citazione o tra le costanti, e ALMENO UNO dalla citazione; `stated_value` diverso dal ricalcolo."""
    from .grounding import is_grounded
    if not isinstance(ex, dict):
        return False, "campo execution assente o non valido"
    expr = str(ex.get("expression") or "")
    quote = str(ex.get("contested_quote") or "")
    if not expr or len(expr) > _MAX_EXPR or not re.fullmatch(r"[0-9.+\-*/() ]+", expr):
        return False, "espressione assente, troppo lunga o con caratteri non ammessi"
    try:
        tree = ast.parse(expr, mode="eval")
        ops = _operandi_ast(tree)
        got = _calc(tree)
        res, dres = _valore(ex.get("result"))
        stated, dst = _valore(ex.get("stated_value"))
    except (ValueError, SyntaxError, ZeroDivisionError, TypeError, RecursionError, MemoryError, OverflowError):
        return False, "espressione o valori non validi"
    if not _math.isfinite(got):
        return False, "ricalcolo non finito"
    tol = 0.5 * 10 ** (-dres) + 1e-9
    if abs(got - res) > tol:                                                     # (1)
        return False, f"ricalcolo {got:g} diverso dal risultato dichiarato {ex.get('result')}"
    if not is_grounded(quote, source):                                           # (2)
        return False, "citazione del passo contestato non letterale"
    _conv = convenzione_numeri(source)                                            # 2E-e
    qn = set(numeri_stretti(quote, _conv))
    if round(stated, 9) not in qn:                                               # (3)
        return False, "il valore dichiarato non compare (in lettura univoca) nella citazione"
    ops_r = [round(o, 9) for o in ops]
    if not all(o in qn or o in COSTANTI for o in ops_r) or not any(o in qn for o in ops_r):   # (4)
        return False, "operandi non ancorati alla citazione (almeno uno deve venirne)"
    if abs(stated - got) <= max(tol, 0.5 * 10 ** (-dst) + 1e-9):                 # (5)
        return False, "nessuna contraddizione: il ricalcolo coincide con il valore dichiarato"
    try:                                                                          # (6) 2E-d
        _prec = _precisioni_citazione(quote, _conv)
        lo, hi = _intervallo(tree, _prec)
    except (ValueError, ZeroDivisionError, OverflowError):
        return False, "intervallo del ricalcolo non determinabile (divisore che può essere zero)"
    hs = max(0.5 * 10 ** (-dst), _prec.get(round(stated, 9), 0.0))   # precisione come scritta nel testo, non nel campo JSON
    if stated + hs >= lo - 1e-9 and stated - hs <= hi + 1e-9:
        return False, (f"nessuna contraddizione oltre l'arrotondamento degli operandi: ricalcolo tra {lo:g} e {hi:g}, "
                       f"dichiarato {stated:g}")
    return True, f"il testo dichiara {stated:g}, il ricalcolo {expr} = {ex.get('result')}"


# ---------------- lotto 2E-d: tolleranza propagata dagli operandi ----------------
def _precisioni_citazione(text: str, convenzione: str = "it") -> dict:
    """valore -> mezza unità dell'ultima cifra scritta (stessa lettura di numeri_stretti); vale la più grossolana."""
    t = _DATA_RE.sub(" ", _negativi_contabili(text))
    out = {}
    for tok in _TOK_RE.findall(t):
        neg = tok.startswith("-")
        r = _leggi_token(tok[1:] if neg else tok, convenzione)
        if r is None:
            continue
        v = round(-r[0] if neg else r[0], 9); h = 0.5 * 10 ** (-r[1])
        out[v] = max(out.get(v, 0.0), h)
    return out


def _intervallo(node, prec: dict):
    if isinstance(node, ast.Expression):
        return _intervallo(node.body, prec)
    if isinstance(node, ast.Constant):
        v = float(node.value); r = round(v, 9)
        if r in COSTANTI and isinstance(node.value, int):
            return (v, v)
        h = prec.get(r, prec.get(round(-v, 9), 0.0))
        return (v - h, v + h)
    if isinstance(node, ast.UnaryOp):
        a, b = _intervallo(node.operand, prec)
        return (-b, -a) if isinstance(node.op, ast.USub) else (a, b)
    if isinstance(node, ast.BinOp):
        a, b = _intervallo(node.left, prec); c, d = _intervallo(node.right, prec)
        if isinstance(node.op, ast.Add):
            return (a + c, b + d)
        if isinstance(node.op, ast.Sub):
            return (a - d, b - c)
        if isinstance(node.op, ast.Mult):
            v = (a * c, a * d, b * c, b * d); return (min(v), max(v))
        if isinstance(node.op, ast.Div):
            if c <= 0 <= d:
                raise ZeroDivisionError("divisore che può essere zero")
            v = (a / c, a / d, b / c, b / d); return (min(v), max(v))
    raise ValueError("non aritmetica")


def conta_sovrapposte(s: str, q: str) -> int:
    if not q:
        return 0
    n = i = 0
    while True:
        i = s.find(q, i)
        if i < 0:
            return n
        n += 1
        i += 1


def citazione_breve_unica(quote: str, source: str, *, minimo: int = 16, massimo: int = 30) -> bool:
    """S2': 16 <= L < 30 e una sola occorrenza nel testo (occorrenze sovrapposte comprese)."""
    q, s = normalize(quote), normalize(source)
    return minimo <= len(q) < massimo and conta_sovrapposte(s, q) == 1
