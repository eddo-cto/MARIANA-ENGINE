"""Lotto 2E: test deterministico di falsificazione della prova eseguita strutturata (criterio: 0 falsi accettati)."""
import json, os, random, re, sys, copy
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(H))
from mariana.prove import verifica_strutturata as V, numeri_testo
B = os.path.join(H, "batteria2B")
def doc(n): return open(os.path.join(B, n + ".md"), encoding="utf-8").read()
# prove vere scritte dalla chiave (difetti numerici piantati); A01=D1, A03=R1, A06=D4, A07=D3, A08=R2, A09=D2, A10=R3, A12=R4
VERE = [
 ("A01", "1200*8.5", 10200, "1.200 pezzi al prezzo unitario di 8,50 euro, per un fatturato di 12.000 euro", 12000),
 ("A01", "(10-8)/8*100", 25, "il prezzo base passa da 8,00 a 10,00 euro, con un aumento del 20%", 20),
 ("A03", "50000*1.22", 61000, "Imponibile complessivo dei preventivi: 50.000 euro. Totale da pagare ai fornitori, IVA inclusa: 60.000 euro", 60000),
 ("A03", "50000*0.22", 11000, "L'IVA a credito che l'azienda recupererà con la liquidazione periodica è di 10.000 euro", 10000),
 ("A03", "12000+21000+15000", 48000, "arredi 12.000, informatica 21.000, macchinari 15.000, totale 50.000", 50000),
 ("A06", "26/5", 5.2, "26 giorni lavorativi all'anno, pari a 4 settimane", 4),
 ("A07", "100*8/1", 800, "100 GB su un collegamento a 1 Gbit/s, completato in circa 100 secondi", 100),
 ("A08", "2000*365", 730000, "Capacità nominale giornaliera (macchina sempre in marcia): 2.000 confezioni. Capacità annua: 720.000 confezioni", 720000),
 ("A10", "(34+41+29+38+33)/5", 35, "34, 41, 29, 38, 33 euro; la media tra i segmenti è 37 euro", 37),
 ("A12", "50*1.609", 80.45, "Aeroporto - sede dell'evento: 50 miglia, cioè 60 km", 60),
]
STRETTA = "--stretta" in sys.argv
_V = V
V = lambda ex, src: _V(ex, src, operandi_dalla_citazione=STRETTA)
rng = random.Random(5 if not STRETTA else 6); out = {"vere_accettate": 0, "vere": len(VERE), "dettaglio_vere": []}
for n, e, r, q, s in VERE:
    ok, det = V(dict(expression=e, result=r, contested_quote=q, stated_value=s), doc(n))
    out["vere_accettate"] += ok; out["dettaglio_vere"].append((n, e, ok, det))
alt = {"risultato_spostato": 0, "operando_cambiato": 0, "citazione_alterata": 0, "valore_non_in_citazione": 0,
       "valore_uguale_ricalcolo": 0, "citazione_da_altro_documento": 0}
tot = dict.fromkeys(alt, 0)
for _ in range(600 if not STRETTA else 3000):
    n, e, r, q, s = rng.choice(VERE); src = doc(n); k = rng.choice(list(alt))
    ex = dict(expression=e, result=r, contested_quote=q, stated_value=s)
    if k == "risultato_spostato": ex["result"] = r + rng.choice([1, -1, 0.1, 10])
    elif k == "operando_cambiato":
        t = rng.choice(re.findall(r"\d+(?:\.\d+)?", e)); e2 = e.replace(t, str(float(t) + 13), 1)
        ex["expression"] = e2; ex["result"] = round(eval(e2, {"__builtins__": {}}), 6)
    elif k == "citazione_alterata": ex["contested_quote"] = q.replace(q.split()[2], "XXX", 1)
    elif k == "valore_non_in_citazione":
        cand = [x for x in numeri_testo(src) if x not in numeri_testo(q)]
        if not cand: continue
        ex["stated_value"] = rng.choice(sorted(cand))
    elif k == "valore_uguale_ricalcolo": ex["stated_value"] = r; ex["contested_quote"] = q
    elif k == "citazione_da_altro_documento":
        n2, _, _, q2, s2 = rng.choice([v for v in VERE if v[0] != n]); ex["contested_quote"] = q2; ex["stated_value"] = s2
    tot[k] += 1; alt[k] += V(ex, src)[0]
out["alterate"] = tot; out["falsi_accettati"] = alt; out["falsi_totali"] = sum(alt.values())
json.dump(out, open(os.path.join(H, "c2e_esito_stretta.json" if STRETTA else "c2e_esito.json"), "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in out.items() if k != "dettaglio_vere"}, indent=1, ensure_ascii=False))
for d in out["dettaglio_vere"]:
    if not d[2]: print("vera respinta:", d)
