"""Banco B (addendum 12), scritto prima di leggere chiavi o pacchetti.
Per ogni documento legge il pacchetto del piantatore e la chiave privata; scrive il pacchetto per i SISTEMI con
identificativi opachi (l'id del piantatore contiene la lettera dello strato) in ordine mescolato con seme fisso, e
toglie "origine" e "parte" alle alterazioni dello strato A. La mappa id opaco -> id piantatore resta privata."""
import json, glob, os, random
B = '/home/claude/p5/bancoB'; P = '/home/claude/privato'
voci = []
for d in sorted(glob.glob(f'{B}/*/pacchetto.json')):
    k = os.path.basename(os.path.dirname(d))
    strato = {c["id"]: c["strato"] for c in json.load(open(f'{P}/p5_chiaveB/{k}.json'))}
    for a in json.load(open(d)):
        voci.append((k, a, strato[a["id"]]))
random.Random("P5-bancoB-pacchetti-2027-01-02").shuffle(voci)
mappa = {}; per_doc = {}
for n, (k, a, s) in enumerate(voci, 1):
    o = f"S{n:03d}"; mappa[o] = {"doc": k, "id": a["id"]}
    b = {"id": o, "X": a["X"], "p": a["p"], "t": a["t"], "tabella": a["tabella"]}
    if s != "A":
        for c in ("origine", "parte"):
            if c in a: b[c] = a[c]
    per_doc.setdefault(k, []).append(b)
for k, L in per_doc.items():
    json.dump(sorted(L, key=lambda x: x["id"]), open(f'{B}/{k}/pacchetto_sistemi.json', 'w'), indent=1)
json.dump(mappa, open(f'{P}/p5_mappaB.json', 'w'), indent=1)
print("alterazioni impacchettate", len(mappa), "documenti", len(per_doc))
