"""referto.py — il referto scritto di Mariana, generato dal ledger in modo deterministico.

La prima pagina è sempre una sintesi visiva in quattro quadranti. La classe di ogni rilievo viene solo dal
verdetto del nucleo e dalla posta dichiarata; il narratore non sceglie nulla.

Base dichiarata (regole fisse, versione QUADRANTI_V):
  VERDE   verificato e sicuro: verdetto artefatto_regge, salvo i "regge" che poggiano solo sulla difesa
          dell'auditor (defense_holds) o che dichiarano un documento mancante (UNSETTLED), che vanno al BIANCO
          come fa referto_guard (regola 4).
  ROSSO   rilievi gravi: accusa_vince o accusa_ridimensionata con posta high.
  GIALLO  rilievi minori: accusa_vince o accusa_ridimensionata con posta medium o low.
  BIANCO  non valutabile internamente: da_leggere, conteso, pending, e i "regge" esclusi dal verde.
  Tasso   = rilievi del quadrante / rilievi vivi del ledger (esclusi i superseded).
  Affidabilità del verde = base d'errore misurata del codice fonte della difesa (rank_fonti.BASI); se la
          difesa non porta un codice fonte la base è "non tarata" e il referto lo scrive.

Nel grafico ogni quadrante ha gli stessi assi: x = gravità (posta bassa, media, alta), y = dimensione della
tassonomia fissa; ogni bolla è un cluster (stessa dimensione, stessa posta), con area proporzionale al numero
di rilievi. La posta decide solo rosso contro giallo tra rilievi già condannati dal nucleo: non decide mai se un
difetto c'è (quella è la regola GAUGE del nucleo).
"""
from __future__ import annotations

import html
import re
import math
from collections import Counter

from .rank_fonti import BASI, _wilson
from .referto_guard import check_referto_consistency

QUADRANTI_V = "Q1"
DIMENSIONI = ["premises", "inputs", "mechanisms", "outputs", "boundary", "interface"]
DIM_IT = {"premises": "premesse", "inputs": "dati in ingresso", "mechanisms": "meccanismi",
          "outputs": "conclusioni", "boundary": "perimetro", "interface": "interfacce", "altro": "altro"}
POSTE = ["low", "medium", "high"]
POSTA_IT = {"low": "bassa", "medium": "media", "high": "alta"}
CONDANNE = {"accusa_vince", "accusa_ridimensionata"}
VERDETTO_IT = {"accusa_vince": "difetto confermato", "accusa_ridimensionata": "difetto, facile da correggere",
               "artefatto_regge": "regge", "da_leggere": "da leggere alla fonte", "conteso": "conteso, serve l'esperto",
               "pending": "in sospeso"}

# Colori di stato fissi (palette di stato del sistema grafico: mai usati per serie).
Q = {
    "verde": {"nome": "Verificato e sicuro", "fill": "#0aac23", "bg": "#e9f7eb", "ink": "#ffffff", "icona": "✓"},
    "giallo": {"nome": "Rilievi minori", "fill": "#fbb315", "bg": "#fef6e2", "ink": "#0b0b0b", "icona": "!"},
    "rosso": {"nome": "Rilievi gravi", "fill": "#dc3c3d", "bg": "#fbe9e9", "ink": "#ffffff", "icona": "✕"},
    "bianco": {"nome": "Non valutabile", "fill": "#8a8a8a", "bg": "#ffffff", "ink": "#ffffff", "icona": "?"},
}
ORDINE = ["verde", "rosso", "giallo", "bianco"]  # posizioni: alto-sx, alto-dx, basso-sx, basso-dx


def _data(t) -> str:
    try:
        import datetime
        return datetime.datetime.fromtimestamp(float(t), datetime.timezone.utc).strftime("%d/%m/%Y %H:%M UTC")
    except (TypeError, ValueError):
        return str(t or "")


def _e(x) -> str:
    return html.escape("" if x is None else str(x))


def _ids_difesa_sola(ledger: dict) -> set:
    out = set()
    for d in ledger.get("defense_holds") or []:
        out.add(d.get("id") if isinstance(d, dict) else d)
    return out


def _unsettled(f: dict, ledger: dict) -> bool:
    base = set(ledger.get("evidence_base") or [])
    return f.get("verdict") == "artefatto_regge" and any(d not in base for d in (f.get("requires_docs") or []))


def classifica(f: dict, ledger: dict) -> tuple[str, str]:
    """(quadrante, motivo) per un rilievo del ledger. Deterministica."""
    v = f.get("verdict")
    if v in CONDANNE:
        return ("rosso", "condannato, posta alta") if f.get("posta") == "high" else ("giallo", "condannato, posta non alta")
    if v == "artefatto_regge":
        if f.get("id") in _ids_difesa_sola(ledger):
            return "bianco", "regge solo sulla difesa dell'auditor"
        if _unsettled(f, ledger):
            return "bianco", "regge ma dichiara un documento mancante"
        return "verde", "regge su un fatto"
    return "bianco", VERDETTO_IT.get(v, str(v))


def _vivi(ledger: dict) -> list[dict]:
    return [f for f in ledger.get("findings", []) if not f.get("superseded_by")]


def _base_difesa(f: dict):
    """(errori, n) della base misurata per la difesa di un verde, o None se non tarata."""
    sc = (f.get("defense") or {}).get("source_code") or {}
    h, r = sc.get("H"), sc.get("R")
    if h in ("H0", "H1", "H2"):
        e, n, _ = BASI[("letto", None)]
        return e, n
    if (h, r) in BASI:
        e, n, _ = BASI[(h, r)]
        return e, n
    return None


def sintesi(ledger: dict) -> dict:
    vivi = _vivi(ledger)
    tot = len(vivi) or 1
    per = {k: [] for k in Q}
    for f in vivi:
        q, motivo = classifica(f, ledger)
        per[q].append((f, motivo))
    out = {"totale": len(vivi), "versione_regole": QUADRANTI_V, "quadranti": {}}
    for k, lst in per.items():
        n = len(lst)
        d = {"n": n, "tasso": n / tot, "per_posta": dict(Counter(f.get("posta") for f, _ in lst)),
             "per_verdetto": dict(Counter(f.get("verdict") for f, _ in lst)),
             "motivi": dict(Counter(m for _, m in lst)),
             "cluster": dict(Counter((f.get("taxonomy_cell") if f.get("taxonomy_cell") in DIMENSIONI else "altro",
                                      f.get("posta") if f.get("posta") in POSTE else "low") for f, _ in lst))}
        if k == "verde":
            basi = [_base_difesa(f) for f, _ in lst]
            tarati = [b for b in basi if b]
            d["tarati"] = len(tarati)
            if tarati:
                # base più sfavorevole tra quelle usate (prudenziale)
                e, nn = max(tarati, key=lambda b: _wilson(*b)[2])
                p, lo, hi = _wilson(e, nn)
                d["affidabilita"] = {"errore_atteso": p, "ic95_alto": hi, "n_base": nn}
        out["quadranti"][k] = d
    return out


def manifesto(ledger: dict) -> list[dict]:
    """Manifesto di presentazione per referto_guard: verde=holds, giallo/rosso=defect, bianco=open."""
    m = []
    for f in _vivi(ledger):
        q, _ = classifica(f, ledger)
        m.append({"id": f.get("id"), "presented_as": {"verde": "holds", "bianco": "open"}.get(q, "defect"),
                  "presented_posta": f.get("posta")})
    for r in ledger.get("root_support") or []:
        m.append({"root_id": r.get("id"), "presented_as": "conclusion" if r.get("label") == "sostenuta" else "hypothesis"})
    return m


# ---------------------------------------------------------------- grafico

def svg_quadranti(s: dict) -> str:
    W, H = 900, 640
    mx, my = 20, 20
    gw, gh = (W - 2 * mx - 16) / 2, (H - 2 * my - 16) / 2
    top_h, left_w = 62, 104   # intestazione del quadrante, etichette delle righe
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
           f'aria-label="Sintesi in quattro quadranti" font-family="Helvetica, Arial, sans-serif">']
    tot = s["totale"]
    nmax = max([c for q in s["quadranti"].values() for c in q["cluster"].values()] + [1])
    righe = DIMENSIONI + (["altro"] if any(d == "altro" for q in s["quadranti"].values() for d, _ in q["cluster"]) else [])
    for i, k in enumerate(ORDINE):
        qx = mx + (i % 2) * (gw + 16)
        qy = my + (i // 2) * (gh + 16)
        st, d = Q[k], s["quadranti"][k]
        bordo = "#c2c2c2" if k == "bianco" else st["fill"]
        out.append(f'<rect x="{qx}" y="{qy}" width="{gw}" height="{gh}" rx="10" fill="{st["bg"]}" '
                   f'stroke="{bordo}" stroke-width="2"/>')
        # intestazione: icona + nome + numero e tasso
        out.append(f'<circle cx="{qx + 22}" cy="{qy + 24}" r="12" fill="{st["fill"]}"/>'
                   f'<text x="{qx + 22}" y="{qy + 29}" text-anchor="middle" font-size="14" font-weight="700" '
                   f'fill="{st["ink"]}">{st["icona"]}</text>')
        out.append(f'<text x="{qx + 42}" y="{qy + 29}" font-size="16" font-weight="700" fill="#0b0b0b">'
                   f'{_e(st["nome"])}</text>')
        out.append(f'<text x="{qx + gw - 14}" y="{qy + 30}" text-anchor="end" font-size="22" font-weight="700" '
                   f'fill="#0b0b0b">{d["tasso"]:.0%}</text>')
        sotto = f'{d["n"]} di {tot} rilievi'
        if k == "verde":
            a = d.get("affidabilita")
            sotto += (f' · errore atteso ≤ {a["ic95_alto"]:.1%} su {d["tarati"]} tarati' if a
                      else ' · affidabilità non tarata (difese senza codice fonte)')
        elif k in ("giallo", "rosso"):
            pv = d["per_verdetto"]
            sotto += f' · {pv.get("accusa_vince", 0)} confermati, {pv.get("accusa_ridimensionata", 0)} facili da correggere'
        else:
            mot = sorted(d["motivi"].items(), key=lambda t: -t[1])[:2]
            sotto += " · " + ", ".join(f"{n} {m}" for m, n in mot) if mot else ""
        out.append(f'<text x="{qx + 42}" y="{qy + 48}" font-size="11.5" fill="#4a4a4a">{_e(sotto)}</text>')
        # area del grafico interno
        px0, py0 = qx + left_w, qy + top_h
        pw, ph = gw - left_w - 14, gh - top_h - 30
        rh = ph / len(righe)
        cw = pw / 3
        for r, dim in enumerate(righe):
            y = py0 + rh * (r + 0.5)
            out.append(f'<line x1="{px0}" y1="{y}" x2="{px0 + pw}" y2="{y}" stroke="#e7e7e7" stroke-width="1"/>')
            out.append(f'<text x="{px0 - 8}" y="{y + 4}" text-anchor="end" font-size="10.5" fill="#4a4a4a">'
                       f'{_e(DIM_IT[dim])}</text>')
        for c, p in enumerate(POSTE):
            x = px0 + cw * (c + 0.5)
            out.append(f'<text x="{x}" y="{py0 + ph + 18}" text-anchor="middle" font-size="10.5" fill="#4a4a4a">'
                       f'{POSTA_IT[p]}</text>')
        out.append(f'<text x="{px0 - 8}" y="{py0 + ph + 18}" text-anchor="end" font-size="9.5" '
                   f'fill="#6b6b6b">gravità →</text>')
        rmax = min(rh, cw) * 0.48
        for (dim, p), n in sorted(d["cluster"].items()):
            x = px0 + cw * (POSTE.index(p) + 0.5)
            y = py0 + rh * (righe.index(dim) + 0.5)
            rr = max(7.0, rmax * math.sqrt(n / nmax))
            out.append(f'<g><title>{_e(st["nome"])}: {n} rilievi, {_e(DIM_IT[dim])}, gravità {POSTA_IT[p]}</title>'
                       f'<circle cx="{x}" cy="{y}" r="{rr:.1f}" fill="{st["fill"]}" stroke="{st["bg"]}" '
                       f'stroke-width="2"/>'
                       f'<text x="{x}" y="{y + 4}" text-anchor="middle" font-size="11" font-weight="700" '
                       f'fill="{st["ink"]}">{n}</text></g>')
        if not d["n"]:
            out.append(f'<text x="{px0 + pw / 2}" y="{py0 + ph / 2}" text-anchor="middle" font-size="12" '
                       f'fill="#6b6b6b">nessun rilievo</text>')
    out.append("</svg>")
    return "".join(out)


def barra_soglia(s: dict) -> str:
    """Barra unica delle quattro quote: la soglia visiva del lavoro."""
    W = 900
    x = 0.0
    parti = []
    for k in ["verde", "giallo", "rosso", "bianco"]:
        t = s["quadranti"][k]["tasso"]
        w = W * t
        if w <= 0:
            continue
        st = Q[k]
        stroke = ' stroke="#c2c2c2" stroke-width="1"' if k == "bianco" else ""
        parti.append(f'<rect x="{x + 1:.1f}" y="0" width="{max(w - 2, 1):.1f}" height="26" rx="4" fill="'
                     f'{"#f2f2f2" if k == "bianco" else st["fill"]}"{stroke}><title>{_e(st["nome"])} {t:.0%}</title></rect>')
        if w > 34:
            ink = "#0b0b0b" if k in ("giallo", "bianco") else "#ffffff"
            parti.append(f'<text x="{x + w / 2:.1f}" y="18" text-anchor="middle" font-size="12" font-weight="700" '
                         f'fill="{ink}">{st["icona"]} {t:.0%}</text>')
        x += w
    return (f'<svg viewBox="0 0 {W} 26" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Quote dei quadranti" '
            f'font-family="Helvetica, Arial, sans-serif">{"".join(parti)}</svg>')


# ---------------------------------------------------------------- prima pagina leggibile (Q1, impaginazione v2)

TITOLI = {"verde": "Regge alla verifica", "giallo": "Problemi minori", "rosso": "Problemi gravi",
          "bianco": "Da verificare a mano"}
SPIEGA = {"verde": "Punti messi alla prova che hanno retto, su un fatto citato dal documento.",
          "giallo": "Difetti reali ma di gravità bassa o media.",
          "rosso": "Difetti reali di gravità alta: vanno corretti per primi.",
          "bianco": "Il motore non può decidere da solo: serve leggere la fonte o il parere di un esperto."}
STATO_IT = {"BLOCKED_OPEN_ITEMS": "Audit non chiuso: restano punti aperti",
            "EXTERNAL_REVIEW_PENDING": "Chiuso internamente: serve il revisore esterno",
            "INVALID_RUN": "Corsa non valida: mancano passaggi obbligatori"}
GOV_IT = {"NOT_INTERNALLY_VERIFIABLE": "non verificabile dall'interno",
          "RELIABLE_WITH_RESERVATIONS": "affidabile con riserve"}


def _puntini(lst: list, k: str) -> str:
    """Un punto per rilievo; nel rosso e nel giallo il punto pieno è un difetto confermato, il cerchio vuoto uno
    facile da correggere; nel bianco il pieno è 'da leggere', il vuoto 'conteso'. Ordinati per gravità."""
    st = Q[k]
    ordine = {"high": 0, "medium": 1, "low": 2}
    lst = sorted(lst, key=lambda t: (ordine.get(t[0].get("posta"), 3), str(t[0].get("id"))))
    r, passo, per_riga = 6, 16, 18
    out = []
    for i, (f, _) in enumerate(lst):
        x = r + 2 + (i % per_riga) * passo
        y = r + 2 + (i // per_riga) * passo
        vuoto = f.get("verdict") in ("accusa_ridimensionata", "conteso")
        fill = "none" if vuoto else st["fill"]
        stroke = st["fill"]
        if k == "bianco" and f.get("verdict") == "artefatto_regge":
            fill, stroke = "#d6d6d6", "#d6d6d6"
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2">'
                   f'<title>{_e(f.get("id"))} · {_e(f.get("element"))}</title></circle>')
    righe = max(1, math.ceil(len(lst) / per_riga))
    h = righe * passo + 4
    return f'<svg width="{per_riga * passo + 4}" height="{h}" role="img" aria-label="{len(lst)} rilievi">{"".join(out)}</svg>'


def prima_pagina(ledger: dict, s: dict, gruppi: dict, gov: str) -> str:
    q = s["quadranti"]
    tot = s["totale"]
    probl = q["giallo"]["n"] + q["rosso"]["n"]
    frase = (f"Su {tot} punti controllati: <b>{q['verde']['n']} reggono</b>, <b>{probl} hanno un problema</b> "
             f"(di cui <b>{q['rosso']['n']} gravi</b>) e <b>{q['bianco']['n']} vanno verificati a mano</b>.")
    p = [f"<p class='frase'>{frase}</p>", barra_soglia(s),
         "<div class='legenda'>Barra: quota di ogni gruppo sul totale. Più c'è bianco, più lavoro resta a un lettore umano.</div>",
         "<div class='griglia'>"]
    ordine_posta = {"high": 0, "medium": 1, "low": 2}
    for k in ORDINE:
        st, d = Q[k], q[k]
        bg = "#ffffff" if k == "bianco" else st["bg"]
        bordo = "#c2c2c2" if k == "bianco" else st["fill"]
        ink = st["ink"] if k != "bianco" else "#ffffff"
        if k == "verde":
            a = d.get("affidabilita")
            extra = (f"Affidabilità: errore atteso sotto il {a['ic95_alto']:.1%} ({d['tarati']} punti con fonte tarata)." if a
                     else "Affidabilità non misurata: le difese non indicano una fonte tarata.")
        elif k in ("giallo", "rosso"):
            pv = d["per_verdetto"]
            extra = (f"● {pv.get('accusa_vince', 0)} confermati &nbsp; ○ {pv.get('accusa_ridimensionata', 0)} facili da correggere")
        else:
            pv = d["per_verdetto"]
            altri = d["n"] - pv.get("da_leggere", 0) - pv.get("conteso", 0)
            extra = (f"● {pv.get('da_leggere', 0)} da leggere alla fonte &nbsp; ○ {pv.get('conteso', 0)} da esperto"
                     + (f" &nbsp; <span style='color:#a0a0a0'>●</span> {altri} reggono ma senza prova sufficiente" if altri else ""))
        top = sorted(gruppi[k], key=lambda t: (ordine_posta.get(t[0].get("posta"), 3), str(t[0].get("id"))))[:3]
        voci = "".join(f"<li>{_e(str(f.get('element') or '')[:90])}</li>" for f, _ in top)
        p.append(f"<div class='box' style='background:{bg};border-color:{bordo}'>"
                 f"<div class='testa'><span class='ico' style='background:{st['fill']};color:{ink}'>{st['icona']}</span>"
                 f"<span class='tit'>{_e(TITOLI[k])}</span><span class='pct'>{d['tasso']:.0%}</span></div>"
                 f"<div class='num'>{d['n']} punti su {tot}</div>"
                 f"<div class='spiega'>{_e(SPIEGA[k])}</div>"
                 f"<div class='punti'>{_puntini(gruppi[k], k)}</div>"
                 f"<div class='extra'>{extra}</div>"
                 + (f"<div class='primi'>{'I principali' if k != 'verde' else 'Ad esempio'}:<ul>{voci}</ul></div>" if voci else
                    "<div class='primi'>Nessun punto in questo gruppo.</div>")
                 + "</div>")
    p.append("</div>")
    stato = STATO_IT.get(ledger.get("completion_state"), ledger.get("completion_state"))
    rb = ledger.get("roles_blind")
    rs = ledger.get("root_support_summary") or {}
    gv = next((v for kk, v in GOV_IT.items() if kk in gov), gov)
    righe = [stato,
             "Controllo indipendente esterno: " + ("no (solo il sistema stesso)" if ledger.get("independence_level") == 1
                                                   else f"livello {ledger.get('independence_level')}"),
             "Ruoli di controllo separati tra loro: " + {True: "sì, attestato", False: "no", None: "non attestato"}.get(rb, str(rb)),
             f"Cause comuni confermate da un giudice cieco: {rs.get('sostenuta', 0)} su {rs.get('n', 0)}",
             f"Giudizio del sistema su sé stesso: {gv}"]
    p.append("<ul class='stati'>" + "".join(f"<li>{_e(r)}</li>" for r in righe) + "</ul>")
    p.append("<div class='nota'>Il verde non è una certificazione: il motore non dichiara mai valido un documento da solo. "
             "Il colore di ogni punto viene dal verdetto del motore; la gravità decide solo tra giallo e rosso. "
             "Il dettaglio di ogni punto è nelle pagine seguenti.</div>")
    return "".join(p)


# ---------------------------------------------------------------- documento

_CSS = """
body{font-family:Helvetica,Arial,sans-serif;color:#0b0b0b;max-width:940px;margin:24px auto;padding:0 16px;font-size:13px;line-height:1.45}
h1{font-size:22px;margin:0 0 4px} h2{font-size:16px;margin:26px 0 8px;border-bottom:1px solid #e7e7e7;padding-bottom:4px}
.meta{color:#4a4a4a;font-size:12px;margin-bottom:12px} .stato{display:flex;gap:10px;flex-wrap:wrap;margin:10px 0 14px}
.stato div{border:1px solid #e7e7e7;border-radius:8px;padding:6px 10px} .stato b{display:block;font-size:13px}
.stato span{font-size:11px;color:#4a4a4a} .nota{font-size:11px;color:#4a4a4a;margin-top:6px}
table{border-collapse:collapse;width:100%;font-size:12px;margin:6px 0} th,td{border-bottom:1px solid #e7e7e7;padding:5px 6px;text-align:left;vertical-align:top}
th{font-weight:700;background:#fafafa} .tag{display:inline-block;border-radius:4px;padding:0 6px;font-weight:700;font-size:11px}
.flag{font-family:ui-monospace,Menlo,monospace;font-size:11px;white-space:pre-wrap;background:#fafafa;border:1px solid #e7e7e7;border-radius:6px;padding:6px;margin:4px 0}
.pagina1{page-break-after:always} .frase{font-size:17px;margin:6px 0 10px}
.legenda{font-size:11px;color:#4a4a4a;margin:4px 0 12px} .griglia{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.box{border:2px solid;border-radius:12px;padding:12px 14px} .testa{display:flex;align-items:center;gap:8px}
.ico{display:inline-flex;width:24px;height:24px;border-radius:12px;align-items:center;justify-content:center;font-weight:700}
.tit{font-size:16px;font-weight:700;flex:1} .pct{font-size:28px;font-weight:700} .num{font-size:12px;color:#4a4a4a;margin:2px 0 4px 32px}
.spiega{font-size:12.5px;margin:4px 0 8px} .punti{margin:4px 0} .extra{font-size:11.5px;color:#2a2a2a;margin:4px 0}
.primi{font-size:11.5px;color:#2a2a2a;margin-top:6px} .primi ul{margin:2px 0 0 16px;padding:0}
.stati{font-size:12px;margin:14px 0 6px 16px;padding:0} .stati li{margin:2px 0} @media print{body{margin:0}}
"""


def _tag(k: str) -> str:
    st = Q[k]
    bg = "#f2f2f2" if k == "bianco" else st["fill"]
    ink = "#0b0b0b" if k in ("giallo", "bianco") else "#ffffff"
    return f'<span class="tag" style="background:{bg};color:{ink}">{st["icona"]} {_e(st["nome"])}</span>'


def _testo(x) -> str:
    if isinstance(x, dict):
        return x.get("text") or x.get("fact") or ""
    return x or ""


def _gruppi(ledger: dict) -> dict:
    g = {k: [] for k in Q}
    for f in _vivi(ledger):
        q, mot = classifica(f, ledger)
        g[q].append((f, mot))
    return g


def genera_html(ledger: dict, governor: str = "", titolo: str | None = None, riservato: bool = True) -> str:
    """HTML autonomo del referto. Fallisce se il manifesto non passa referto_guard."""
    violazioni = check_referto_consistency(ledger, manifesto(ledger))
    if violazioni:
        raise ValueError("referto incoerente con il ledger: " + "; ".join(violazioni))
    s = sintesi(ledger)
    nome = titolo or ledger.get("artifact_name") or ledger.get("artifact_id") or "artefatto"
    rs = ledger.get("root_support_summary") or {}
    righe_gov = [r for r in governor.splitlines() if "verdict=" in r or "reliability verdict:" in r]
    gov = re.split(r"verdict[=:]", righe_gov[0], maxsplit=1)[1].strip() if righe_gov else (
        "non eseguito: eseguire governor_check.py" if not governor.strip() else "vedi residuo")
    rb = ledger.get("roles_blind")
    stato = [
        ("Completamento", ledger.get("completion_state"), "stato del nucleo"),
        ("Indipendenza", f'livello {ledger.get("independence_level")}', "1 = nessun occhio di altro fornitore"),
        ("Ruoli ciechi", {True: "attestati", False: "non ciechi", None: "non attestati"}.get(rb, str(rb)), "R3: role_runs"),
        ("Cause comuni", f'{rs.get("sostenuta", 0)} sostenute su {rs.get("n", 0)}', "giudice cieco"),
        ("Governor", gov, "non certifica sé stesso"),
    ]
    p = [f"<!DOCTYPE html><html lang='it'><head><meta charset='utf-8'><title>Referto Mariana — {_e(nome)}</title>"
         f"<style>{_CSS}</style></head><body>"]
    p.append("<section class='pagina1'>")
    p.append(f"<h1>Referto Mariana — {_e(nome)}</h1>")
    p.append(f"<div class='meta'>{'RISERVATO · ' if riservato else ''}ledger del {_e(_data(ledger.get('created_at')))} · "
             f"impronta {_e(str(ledger.get('content_digest', ''))[:16])} · regole quadranti {QUADRANTI_V}</div>")
    p.append(prima_pagina(ledger, s, _gruppi(ledger), gov))
    p.append("</section>")

    vivi = _vivi(ledger)
    gruppi = {k: [] for k in Q}
    for f in vivi:
        q, mot = classifica(f, ledger)
        gruppi[q].append((f, mot))
    ordine_posta = {"high": 0, "medium": 1, "low": 2}
    for k in ["rosso", "giallo", "bianco", "verde"]:
        lst = sorted(gruppi[k], key=lambda t: (ordine_posta.get(t[0].get("posta"), 3), str(t[0].get("id"))))
        d = s["quadranti"][k]
        p.append(f"<h2>{_tag(k)} {d['n']} rilievi · {d['tasso']:.0%}</h2>")
        if not lst:
            p.append("<p>Nessun rilievo in questo quadrante.</p>")
            continue
        col_extra = "Azione" if k in ("rosso", "giallo") else ("Cosa serve" if k == "bianco" else "Difesa che regge")
        p.append(f"<table><tr><th>Id</th><th>Elemento</th><th>Gravità</th><th>Verdetto</th><th>Rilievo</th>"
                 f"<th>{col_extra}</th></tr>")
        for f, mot in lst:
            if k in ("rosso", "giallo"):
                extra = f.get("action")
            elif k == "bianco":
                extra = mot + (f" — {f.get('action')}" if f.get("action") else "")
            else:
                extra = _testo(f.get("defense"))
            p.append(f"<tr><td>{_e(f.get('id'))}</td><td>{_e(f.get('element'))}</td>"
                     f"<td>{_e(POSTA_IT.get(f.get('posta'), f.get('posta')))}</td>"
                     f"<td>{_e(VERDETTO_IT.get(f.get('verdict'), f.get('verdict')))}</td>"
                     f"<td>{_e(_testo(f.get('accusation'))[:600])}</td><td>{_e(str(extra or '')[:500])}</td></tr>")
        p.append("</table>")

    p.append("<h2>Segnali delle porte (testo del nucleo, invariato)</h2>")
    for fl in ledger.get("flags") or []:
        p.append(f"<div class='flag'>{_e(fl)}</div>")
    p.append("<h2>Residuo per il revisore esterno</h2>")
    p.append("<p>" + _e(governor.strip() or "Governor non eseguito.").replace("\n", "<br>") + "</p>")
    p.append("<h2>Nota di metodo e base dichiarata</h2><ul>")
    p.append(f"<li>Quadranti, regole {QUADRANTI_V}: verde = regge su un fatto; rosso = condannato con posta alta; "
             "giallo = condannato con posta media o bassa; bianco = da leggere, conteso, in sospeso, e i 'regge' che "
             "poggiano solo sulla difesa dell'auditor o su un documento mancante.</li>")
    p.append(f"<li>Tasso = rilievi del quadrante sul totale dei rilievi vivi ({s['totale']}).</li>")
    p.append("<li>Affidabilità del verde: base d'errore misurata per il codice fonte della difesa (errore sui dati letti "
             "2/295; sulla memoria del modello per tipo di fatto 1/58, 6/18, 23/31; misure fatte su Haiku). "
             "Si riporta il limite alto dell'intervallo al 95% della base più sfavorevole usata. Le difese senza codice "
             "fonte non sono tarate.</li>")
    p.append("<li>Il referto passa la verifica deterministica referto_guard: nessun rilievo è presentato più grave o "
             "più solido di quanto dice il ledger, e nessuna causa comune è presentata come conclusione se non è "
             "'sostenuta'.</li>")
    p.append("<li>Limite: i quadranti contano rilievi, non pesano il documento. Un quadrante verde piccolo può "
             "voler dire poche difese messe alla prova, non un documento fragile; un bianco grande dice quanto lavoro "
             "resta a un lettore umano.</li></ul>")
    p.append("</body></html>")
    return "".join(p)
