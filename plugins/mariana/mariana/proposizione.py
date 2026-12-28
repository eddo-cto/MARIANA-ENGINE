"""Mariana — P2: il rilievo come proposizione strutturata (deterministico, nessun modello).

Un ruolo (o un estrattore) scrive accanto all'accusa una `proposizione`:
    {tipo, oggetto, valore_affermato, valore_atteso, regola, fonte_regola, luoghi, conseguenza}
Il codice la valida, la normalizza e decide se due rilievi affermano la stessa cosa (regola D4, PREREG_P2).
Serve a tre usi: fondere i duplicati descritti con citazioni diverse (limite di D2), confrontare i rilievi tra corse
(separare il disaccordo sui verdetti da quello sulla formulazione) e dare a P3 una prova eseguibile per tipo.
Soglie D4 fissate a priori, NON tarate: censite in calibrazioni/INVENTARIO_parametri_non_calibrati.md."""
from __future__ import annotations

import re
import unicodedata

TIPI = ("calcolo", "coerenza", "temporale", "presenza", "norma", "valutazione")
CAMPI = ("tipo", "oggetto", "valore_affermato", "altri_valori", "valore_atteso", "regola", "fonte_regola", "luoghi",
         "conseguenza", "cerca", "etichette")   # P3 v2 `cerca`; P3 v4 `etichette` (una per importo, come stampata)
FAMIGLIA = {"calcolo": "numerico", "coerenza": "numerico"}   # v2: confine calcolo/coerenza ambiguo nei dati
JACCARD_CON_VALORE = 0.3
JACCARD_SENZA_VALORE = 0.6

_VUOTE = frozenset("""il lo la i gli le un una uno di da in con su per tra fra a e o ed che non del della dei delle al
alla ai alle dal dalla nel nella sul sulla è sono come anche più si si' tale quale questo questa nell degli dell all""".split())


class ProposizioneNonValida(ValueError):
    pass


def valida(p: dict) -> dict:
    """Controlla forma e vocabolario; restituisce una copia con i soli campi noti. Solleva ProposizioneNonValida."""
    if not isinstance(p, dict):
        raise ProposizioneNonValida("la proposizione deve essere un oggetto")
    ignoti = set(p) - set(CAMPI)
    if ignoti:
        raise ProposizioneNonValida(f"campi ignoti: {sorted(ignoti)}")
    if p.get("tipo") not in TIPI:
        raise ProposizioneNonValida(f"tipo {p.get('tipo')!r} non in {TIPI}")
    if not str(p.get("oggetto") or "").strip():
        raise ProposizioneNonValida("oggetto vuoto")
    luoghi = p.get("luoghi") or []
    if not isinstance(luoghi, list):
        raise ProposizioneNonValida("luoghi deve essere una lista")
    altri = p.get("altri_valori") or []
    if not isinstance(altri, list):
        raise ProposizioneNonValida("altri_valori deve essere una lista")
    out = {k: p.get(k) for k in CAMPI}
    out["altri_valori"] = altri
    out["luoghi"] = [str(x).strip() for x in luoghi if str(x).strip()]
    cerca = p.get("cerca") or []
    if not isinstance(cerca, list):
        raise ProposizioneNonValida("cerca deve essere una lista")
    out["cerca"] = [str(x).strip() for x in cerca if str(x).strip()][:6]
    etichette = p.get("etichette") or []
    if not isinstance(etichette, list):
        raise ProposizioneNonValida("etichette deve essere una lista")
    out["etichette"] = [str(x).strip() for x in etichette][:6]
    return out


def _testo(s) -> str:
    s = unicodedata.normalize("NFKC", str(s or "")).lower()
    return re.sub(r"\s+", " ", s).strip()


def numero(v):
    """Valore numerico di un importo o percentuale scritti all'italiana o all'inglese; None se non è un numero solo."""
    if isinstance(v, (int, float)) and not isinstance(v, bool):
        return round(float(v), 6)
    s = _testo(v).replace("€", "").replace("euro", "").replace("%", "").replace(" ", "")
    if not s or not re.fullmatch(r"-?[\d.,]+", s):
        return None
    # convenzione italiana (quella dei documenti trattati): punto = migliaia, virgola = decimali
    if "," in s:
        s = s.replace(".", "").replace(",", ".")
    elif re.fullmatch(r"-?\d{1,3}(\.\d{3})+", s):
        s = s.replace(".", "")
    try:
        return round(float(s), 6)
    except ValueError:
        return None


def valore_norm(v):
    """Forma confrontabile del valore affermato: ('n', numero) oppure ('t', testo normalizzato) oppure None."""
    if v is None or _testo(v) == "":
        return None
    n = numero(v)
    return ("n", n) if n is not None else ("t", _testo(v))


def parole(s) -> frozenset:
    return frozenset(w for w in re.findall(r"[^\W\d_]{3,}", _testo(s)) if w not in _VUOTE)


def jaccard(a: frozenset, b: frozenset) -> float:
    return len(a & b) / len(a | b) if (a or b) else 0.0


def pagine(p: dict) -> frozenset:
    out = set()
    for l in p.get("luoghi") or []:
        out.update(re.findall(r"\d+", str(l)))
    return frozenset(out)


def famiglia(tipo) -> str:
    return FAMIGLIA.get(tipo, tipo)


def valori_uguali(va, vb) -> bool:
    """v2: numeri uguali; testi uguali o l'uno contenuto nell'altro (la stessa frase copiata con confini diversi)."""
    if va is None or vb is None or va[0] != vb[0]:
        return False
    if va[0] == "n":
        return va[1] == vb[1]
    return va[1] == vb[1] or (min(len(va[1]), len(vb[1])) >= 8 and (va[1] in vb[1] or vb[1] in va[1]))


def stessa(a: dict, b: dict) -> tuple[bool, str]:
    """Regola D4 v2: (esito, motivo). a e b sono proposizioni già validate."""
    if famiglia(a.get("tipo")) != famiglia(b.get("tipo")):
        return False, "tipo diverso"
    if not (pagine(a) & pagine(b)):
        return False, "nessuna pagina in comune"
    j = jaccard(parole(a.get("oggetto")), parole(b.get("oggetto")))
    va, vb = valore_norm(a.get("valore_affermato")), valore_norm(b.get("valore_affermato"))
    if va is not None and vb is not None:
        if not valori_uguali(va, vb):
            return False, "valore affermato diverso"
        return (j >= JACCARD_CON_VALORE), f"stesso valore, oggetto Jaccard {j:.2f}"
    return (j >= JACCARD_SENZA_VALORE), f"senza valore, oggetto Jaccard {j:.2f}"


def chiave(p: dict) -> str:
    """Firma leggibile, stabile tra corse: tipo | valore | prime parole dell'oggetto in ordine alfabetico."""
    v = valore_norm(p.get("valore_affermato"))
    vs = "" if v is None else (f"{v[1]:g}" if v[0] == "n" else v[1][:40])
    return f"{p.get('tipo')}|{vs}|{' '.join(sorted(parole(p.get('oggetto')))[:6])}"
