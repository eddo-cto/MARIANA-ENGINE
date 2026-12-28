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

from .taratura_p3 import dichiarazione, nota_metodo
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
    "verde": {"nome": "Ha retto ai controlli", "fill": "#0aac23", "bg": "#e9f7eb", "ink": "#ffffff", "icona": "✓"},
    "giallo": {"nome": "Problemi minori", "fill": "#fbb315", "bg": "#fef6e2", "ink": "#0b0b0b", "icona": "!"},
    "rosso": {"nome": "Problemi gravi", "fill": "#dc3c3d", "bg": "#fbe9e9", "ink": "#ffffff", "icona": "✕"},
    "bianco": {"nome": "Da verificare a mano", "fill": "#8a8a8a", "bg": "#ffffff", "ink": "#ffffff", "icona": "?"},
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
    """Rilievi che descrivono il documento: esclusi i superseded e le ipotesi scartate di proposito dai ruoli
    (action_state deliberately_discarded). Le scartate servono a misurare i falsi positivi, non sono punti del
    documento che reggono: contarle nel verde lo gonfierebbe (prova reale rimini1: 5 verdi su 6 erano scartate)."""
    return [f for f in ledger.get("findings", [])
            if not f.get("superseded_by") and f.get("action_state") != "deliberately_discarded"]


def _scartate(ledger: dict) -> int:
    return sum(1 for f in ledger.get("findings", []) if f.get("action_state") == "deliberately_discarded")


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


# ---------------------------------------------------------------- prima pagina (impaginazione v3, vincitrice abvis2)
# A/B con lettori ciechi (abvis1, abvis2): numeri grandi in linguaggio semplice = chiarezza 4.0/5 contro 3.1 della
# versione precedente, accuratezza piena. Il gergo tecnico sta a pagina 2.

TITOLI = {"verde": "Ha retto ai controlli", "rosso": "Problemi gravi", "giallo": "Problemi minori",
          "bianco": "Da verificare a mano"}
STATO_IT = {"BLOCKED_OPEN_ITEMS": "Il controllo non è concluso: restano punti aperti.",
            "EXTERNAL_REVIEW_PENDING": "Il controllo interno è concluso: manca il revisore esterno.",
            "INVALID_RUN": "Il controllo non è valido: mancano passaggi obbligatori."}
GOV_IT = {"NOT_INTERNALLY_VERIFIABLE": "non verificabile dall'interno",
          "RELIABLE_WITH_RESERVATIONS": "affidabile con riserve"}


def _top(gruppi, k, n=3):
    o = {"high": 0, "medium": 1, "low": 2}
    # gravità, poi i confermati prima dei facili da correggere, poi l'id: ordine deterministico
    return sorted(gruppi[k], key=lambda t: (o.get(t[0].get("posta"), 3), t[0].get("verdict") != "accusa_vince",
                                            str(t[0].get("id"))))[:n]


def frase_gruppo(q: dict, k: str) -> str:
    d = q[k]; pv = d["per_verdetto"]
    if k == "verde":
        a = d.get("affidabilita")
        sic = (f"Margine di errore misurato: sotto il {a['ic95_alto']:.0%}." if a
               else "Quanto siano sicuri non è stato misurato.")
        return f"Sono stati messi alla prova e hanno retto. Non è una garanzia assoluta. {sic}"
    if k in ("rosso", "giallo"):
        testa = "Errori importanti, da correggere per primi." if k == "rosso" else "Errori di poco conto."
        return (f"{testa} Confermati: {pv.get('accusa_vince', 0)} · facili da correggere: "
                f"{pv.get('accusa_ridimensionata', 0)}.")
    altri = d["n"] - pv.get("da_leggere", 0) - pv.get("conteso", 0)
    return ("Il sistema non può decidere da solo: non sono errori accertati. Serve leggere i documenti originali "
            f"({pv.get('da_leggere', 0)}) o il parere di un esperto ({pv.get('conteso', 0)})"
            + (f"; {altri} sembrano reggere ma manca una prova" if altri else "") + ".")


def icon_array(s: dict) -> str:
    """Schema in prima pagina (vincitore abvis3 tra le varianti con schema): un quadratino per punto, raggruppati per
    gruppo nell'ordine verde, giallo, rosso, bianco; legenda con numero ed etichetta (mai colore da solo)."""
    q = s["quadranti"]; T = s["totale"]
    per_riga = 20 if T <= 60 else (25 if T <= 150 else 40)
    lato = 22 if T <= 150 else 12
    gap = 4 if T <= 150 else 2
    fill = {k: ("#9a9a9a" if k == "bianco" else Q[k]["fill"]) for k in Q}
    nome = {k: (uno if q[k]["n"] == 1 else molti) for k, uno, molti in (
        ("verde", "ha retto", "hanno retto"), ("giallo", "problema minore", "problemi minori"),
        ("rosso", "problema grave", "problemi gravi"), ("bianco", "da verificare a mano", "da verificare a mano"))}
    out, i = [], 0
    for k in ("verde", "giallo", "rosso", "bianco"):
        for _ in range(q[k]["n"]):
            x = (i % per_riga) * (lato + gap); y = (i // per_riga) * (lato + gap)
            out.append(f'<rect x="{x}" y="{y}" width="{lato}" height="{lato}" rx="{lato // 5}" fill="{fill[k]}"/>')
            i += 1
    W = per_riga * (lato + gap); H = max(1, (T - 1) // per_riga + 1) * (lato + gap)
    leg = "".join(f"<span style='margin-right:14px;font-size:13px'><span style='display:inline-block;width:12px;height:12px;"
                  f"border-radius:3px;background:{fill[k]};margin-right:5px;vertical-align:-1px'></span>"
                  f"<b>{q[k]['n']}</b> {nome[k]}</span>" for k in ("verde", "giallo", "rosso", "bianco"))
    return (f"<div class='leg'>Ogni quadratino è uno dei {T} punti controllati:</div>"
            f"<svg viewBox='0 0 {W} {H}' width='{W}' xmlns='http://www.w3.org/2000/svg' role='img' "
            f"aria-label='{T} punti divisi in quattro gruppi'>{''.join(out)}</svg><div style='margin:6px 0 12px'>{leg}</div>")


DIMENSIONI_IT = {"premises": "premesse", "inputs": "dati di partenza", "mechanisms": "calcoli e procedure",
                 "outputs": "conclusioni", "boundary": "limiti e casi particolari", "interface": "rapporti con altri atti"}


def specchio_sintesi(ledger: dict, s: dict) -> str:
    """Specchio di sintesi del tema: che cosa, di chi, quando, su quali documenti, con quale perimetro.
    Ogni voce del tema è mostrata come 'letta nel documento' solo se il codice l'ha ancorata (tema.py)."""
    from .tema import CAMPI, ETICHETTE
    tema = ledger.get("tema") or {}
    campi = tema.get("campi") or {}
    righe = []
    for c in CAMPI:
        v = campi.get(c)
        if not v:
            continue
        if v.get("ancorato"):
            fonte = f"letto nel documento{', pag. ' + str(v['pagina']) if v.get('pagina') else ''}"
        else:
            fonte = "dichiarato, non confermato dal documento" + (f" ({v['nota']})" if v.get("nota") else "")
        righe.append((ETICHETTE[c], v.get("valore"), fonte))
    if not righe:
        righe.append(("Oggetto dell'analisi", ledger.get("artifact_name"), "solo il nome dato alla corsa: tema non dichiarato"))
    if tema.get("domanda"):
        righe.append(("Domanda posta", tema["domanda"], "dichiarata da chi ha chiesto l'analisi"))
    docs = tema.get("documenti") or []
    if docs:
        dd = "; ".join(f"{d['documento']}" + (f", {d['pagine']} pagine" if d.get("pagine") else "")
                       + f", leggibilità {d['leggibilita']}" for d in docs)
        righe.append(("Documenti esaminati", dd, "manifesto del fascicolo, impronte " +
                      ", ".join(d["sha256"][:8] for d in docs)))
    else:
        righe.append(("Documenti esaminati", ", ".join(ledger.get("evidence_base") or []) or "non dichiarati",
                      "dichiarati nella corsa"))
    base = set(ledger.get("evidence_base") or [])
    mancanti = Counter(d for f in _vivi(ledger) for d in (f.get("requires_docs") or []) if d not in base)
    if mancanti:
        righe.append(("Documenti citati ma non forniti", "; ".join(f"{d.replace('_', ' ')} ({n} {'rilievo' if n == 1 else 'rilievi'})" for d, n in mancanti.most_common(6))
                      + (f"; altri {len(mancanti) - 6}" if len(mancanti) > 6 else ""),
                      "i rilievi che ne dipendono restano da verificare"))
    _cc = ledger.get("covered_cells") or []
    cop = [DIMENSIONI_IT[c] for c in DIMENSIONI_IT if c in _cc] + [c for c in _cc if c not in DIMENSIONI_IT]
    esc = ledger.get("excluded_cells") or {}
    per = ", ".join(cop) or "nessuna"
    if esc:
        per += " — escluse: " + "; ".join(f"{DIMENSIONI_IT.get(c, c)} ({m})" for c, m in esc.items())
    righe.append(("Che cosa è stato controllato", per, "aspetti del documento attaccati dai controllori"))
    q = s["quadranti"]
    def _n(k, uno, molti):
        return f"{q[k]['n']} {uno if q[k]['n'] == 1 else molti}"
    righe.append(("Esito in breve", f"{s['totale']} punti: " + ", ".join([
        _n("rosso", "problema grave", "problemi gravi"), _n("giallo", "problema minore", "problemi minori"),
        _n("bianco", "da verificare a mano", "da verificare a mano"),
        _n("verde", "ha retto ai controlli", "hanno retto ai controlli")]), "dettaglio sotto"))
    p = ["<h2>Specchio di sintesi</h2><table class='specchio'><tr><th>Voce</th><th>Contenuto</th><th>Da dove viene</th></tr>"]
    for a, b, c in righe:
        p.append(f"<tr><td><b>{_e(a)}</b></td><td>{_e(b)}</td><td class='fonte'>{_e(c)}</td></tr>")
    p.append("</table>")
    return "".join(p)


def prima_pagina(ledger: dict, s: dict, gruppi: dict, gov: str) -> str:
    q = s["quadranti"]; T = s["totale"]
    p = [f"<p class='come'>Come leggere questa pagina: abbiamo controllato <b>{T} punti</b> del documento. Ogni punto "
         f"finisce in uno di quattro gruppi. Le percentuali dicono quanti dei {T} punti sono in ciascun gruppo.</p>",
         icon_array(s), "<div class='kpi'>"]
    for k in ["verde", "rosso", "giallo", "bianco"]:
        st = Q[k]; bd = "#c2c2c2" if k == "bianco" else st["fill"]
        p.append(f"<div class='k' style='border-color:{bd}'><div class='l'>{st['icona']} {TITOLI[k]}</div>"
                 f"<div class='n'>{q[k]['n']}</div><div class='s'><b>{q[k]['n']} su {T} punti ({q[k]['tasso']:.0%})</b></div>"
                 f"<div class='s' style='text-align:left;margin-top:6px'>{_e(frase_gruppo(q, k))}</div></div>")
    p.append("</div>")
    r = "".join(f"<li>{_e(f.get('element'))}</li>" for f, _ in _top(gruppi, "rosso", 5))
    b = "".join(f"<li>{_e(f.get('element'))}</li>" for f, _ in _top(gruppi, "bianco", 3))
    p.append(f"<h2>Da correggere per primi</h2><ul>{r or '<li>nessun problema grave</li>'}</ul>"
             f"<h2>Da far verificare a una persona</h2><ul>{b or '<li>nessuno</li>'}</ul>")
    stato = STATO_IT.get(ledger.get("completion_state"), ledger.get("completion_state"))
    esterno = ("Nessun revisore esterno ha ancora controllato questo lavoro." if ledger.get("independence_level") == 1
               else f"Controllo esterno: livello {ledger.get('independence_level')}.")
    if _scartate(ledger):
        p.append(f"<div class='nota'>Non contate qui: {_scartate(ledger)} ipotesi che i controllori hanno scartato di proposito "
                 f"per misurare i propri falsi allarmi (dettaglio a pagina 2).</div>")
    p.append("<h2>Stato del controllo</h2><ul class='stati'>"
             f"<li>{_e(stato)}</li><li>{_e(esterno)}</li>"
             "<li>Il sistema non certifica mai un documento come valido: il giudizio finale spetta a una persona.</li></ul>")
    return "".join(p)


def dettagli_tecnici(ledger: dict, gov: str) -> str:
    rb = ledger.get("roles_blind"); rs = ledger.get("root_support_summary") or {}
    gv = next((v for kk, v in GOV_IT.items() if kk in gov), gov)
    righe = [f"Stato tecnico: {ledger.get('completion_state')}",
             f"Livello di indipendenza: {ledger.get('independence_level')}",
             "Ruoli di controllo separati tra loro: " + {True: "sì, attestato", False: "no", None: "non attestato"}.get(rb, str(rb)),
             f"Cause comuni confermate da un giudice cieco: {rs.get('sostenuta', 0)} su {rs.get('n', 0)}",
             f"Giudizio del sistema su sé stesso: {gv}"]
    return "<h2>Dettagli tecnici del controllo</h2><ul class='stati'>" + "".join(f"<li>{_e(x)}</li>" for x in righe) + "</ul>"


# ---------------------------------------------------------------- documento

_CSS = """
.specchio td{font-size:12px} .specchio .fonte{color:#4a4a4a;font-size:11px} .specchio td:first-child{width:22%}
.p3{font-size:11px;color:#3a3a3a;border-left:3px solid #9a9a9a;padding-left:6px;margin-top:4px}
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
.come{font-size:14px;margin:4px 0 12px} .leg{font-size:12px;color:#2a2a2a;margin:12px 0 4px}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:10px} .k{border:2px solid;border-radius:12px;padding:10px;text-align:center}
.k .n{font-size:40px;font-weight:700} .k .l{font-size:13px;font-weight:700} .k .s{font-size:11.5px;color:#2a2a2a}
.stati{font-size:12px;margin:14px 0 6px 16px;padding:0} .stati li{margin:2px 0} @media print{body{margin:0}}
"""


def _dich_p3(f: dict) -> str:
    """Dichiarazione tarata del controllo automatico P3, accanto al rilievo."""
    prop = f.get("proposizione")
    d = dichiarazione(f.get("prova_tipo"), prop.get("tipo") if isinstance(prop, dict) else None)
    return f"<div class='p3'>{_e(d)}</div>" if d else ""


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


ESITO_ENTE_IT = {"superata": "soglia superata", "rispettata": "entro la soglia", "da_valutare": "da valutare (nessuna soglia ufficiale)",
                 "conforme": "risposta conforme", "difforme": "risposta difforme", "non_sciolta": "risposta non sciolta",
                 "assente": "risposta assente", "non_calcolabile": "non calcolabile"}


def riquadro_ente(ind: dict) -> str:
    """P4: sintesi in prima pagina di ciò che il documento dice sull'ente. Separata dai quadranti dei difetti."""
    from collections import Counter
    c = Counter(e["esito"] for e in ind.get("esiti", []))
    allerta = c["superata"] + c["difforme"] + c["non_sciolta"] + c["assente"]
    return (f"<h2>Cosa dice il documento sull'ente</h2><div class='nota'>Questa parte è separata dai quattro gruppi: non "
            f"riguarda errori del documento ma il rischio finanziario dell'ente e le dichiarazioni dovute. "
            f"<b>{c['superata']}</b> soglie ufficiali superate, <b>{c['da_valutare']}</b> indicatori da valutare (senza soglia "
            f"ufficiale), <b>{c['difforme'] + c['non_sciolta'] + c['assente']}</b> dichiarazioni dovute difformi, non sciolte o "
            f"assenti, <b>{c['non_calcolabile']}</b> controlli non calcolabili. Dettaglio e fonti a pagina 2.</div>"
            if ind.get("esiti") else "")


def sezione_ente(ind: dict) -> str:
    ordine = {"superata": 0, "difforme": 1, "non_sciolta": 2, "assente": 3, "da_valutare": 4, "non_calcolabile": 5,
              "rispettata": 6, "conforme": 7}
    righe = sorted(ind.get("esiti", []), key=lambda e: (ordine.get(e["esito"], 9), e["id"]))
    p = [f"<h2>Indicatori sull'ente — catalogo {_e(ind.get('catalogo'))} {_e(ind.get('versione'))}</h2>",
         "<p>Calcolati dal codice su input estratti due volte in modo indipendente e ritrovati nel testo. Il codice confronta "
         "solo con soglie ufficiali; gli indicatori senza soglia vanno valutati dal professionista.</p>",
         "<table><tr><th>Controllo</th><th>Esito</th><th>Valore</th><th>Soglia</th><th>Dove</th><th>Fonte</th></tr>"]
    for e in righe:
        val = f"{e['valore']:.2f} {e.get('unita', '')}" if "valore" in e else ""
        dove = ", ".join(sorted({str(v.get("pagina")) for v in (e.get("input") or {}).values() if v.get("pagina")})) \
            or str(e.get("pagina") or "")
        p.append(f"<tr><td>{_e(e['domanda'])}</td><td>{_e(ESITO_ENTE_IT.get(e['esito'], e['esito']))}<br><small>"
                 f"{_e(e.get('motivo', ''))}</small></td><td>{_e(val)}</td><td>{_e(e.get('soglia', ''))}</td>"
                 f"<td>{_e(dove)}</td><td><small>{_e(e['fonte'])}</small></td></tr>")
    p.append("</table>")
    if ind.get("input_scartati"):
        p.append("<p><small>Input non usati: " + _e("; ".join(f"{k}: {v}" for k, v in ind["input_scartati"].items()))
                 + "</small></p>")
    return "".join(p)


def genera_html(ledger: dict, governor: str = "", titolo: str | None = None, riservato: bool = True,
                indicatori: dict | None = None) -> str:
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
    p.append(specchio_sintesi(ledger, s))
    p.append(prima_pagina(ledger, s, _gruppi(ledger), gov))
    if indicatori:
        p.append(riquadro_ente(indicatori))
    p.append("</section>")
    p.append(dettagli_tecnici(ledger, gov))
    if indicatori:
        p.append(sezione_ente(indicatori))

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
                     f"<td>{_e(_testo(f.get('accusation'))[:600])}{_dich_p3(f)}</td><td>{_e(str(extra or '')[:500])}</td></tr>")
        p.append("</table>")

    sc = [f for f in ledger.get("findings", []) if f.get("action_state") == "deliberately_discarded"]
    if sc:
        p.append(f"<h2>Ipotesi scartate di proposito ({len(sc)})</h2><p>Ipotesi di difetto che i controllori hanno esaminato e "
                 "scartato, per misurare i propri falsi allarmi. Non sono contate nei quattro gruppi.</p><table><tr><th>Id</th>"
                 "<th>Ipotesi</th><th>Perché è stata scartata</th></tr>")
        for f in sc:
            p.append(f"<tr><td>{_e(f.get('id'))}</td><td>{_e(f.get('element'))}</td>"
                     f"<td>{_e(str(f.get('discard_justification') or '')[:400])}</td></tr>")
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
    if any(isinstance(f.get("prova_tipo"), dict) and f["prova_tipo"].get("esito") for f in vivi):
        p.append(f"<li>{_e(nota_metodo())}</li>")
    p.append("<li>Il referto passa la verifica deterministica referto_guard: nessun rilievo è presentato più grave o "
             "più solido di quanto dice il ledger, e nessuna causa comune è presentata come conclusione se non è "
             "'sostenuta'.</li>")
    p.append("<li>Limite: i quadranti contano rilievi, non pesano il documento. Un quadrante verde piccolo può "
             "voler dire poche difese messe alla prova, non un documento fragile; un bianco grande dice quanto lavoro "
             "resta a un lettore umano.</li></ul>")
    p.append("</body></html>")
    return "".join(p)
