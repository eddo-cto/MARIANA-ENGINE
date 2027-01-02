"""Punteggio banco B (addendum 12), scritto prima di leggere chiavi, revisioni ed esiti.
Uso: p5_punteggio_bancoB.py ESITI.json [nome_sistema]   (ESITI indicizzati per id opaco, formato di analizza)
Verita' per T1: per ogni strato l'insieme atteso e' nodi_cambiati - {X} (vuoto per i refusi) e la classe e' quella
del tipo. Cambi di segno attesi: calcolati qui, non presi dalla chiave: tabella originale (consenso) con le sole
voci nodi_cambiati prese dalla tabella alterata, confronto dei segni di E, W1, W2, W3 con l'originale (cosi' negli
strati B e C il rumore non entra). Errore silenzioso = classe decisa e sbagliata, oppure classe decisa e insieme
sbagliato. Astensione = classe non_decidibile. Casi non deducibili dai dati (dichiarati ora): strato C intero e
strato A con origine nella chiave; tutti gli altri deducibili. T2 solo B e C: voci errate vere = X, nodi_cambiati e
voci del rumore; precisione e richiamo delle voci indicate (campo T2.localizzate, e T2.candidate come descrittivo).
Soglie (fuori campione, solo P5): A, B, D: E2 >= 90%, E3 >= 90%, E4 tutti, E4b <= 5%; non decidibili <= 15% solo
in B e D. C ed E descrittivi. E6 dalla corsa."""
import json, sys
from decimal import Decimal
P = '/home/claude/privato'; B = '/home/claude/p5/bancoB'
R = json.load(open(sys.argv[1])); nome = sys.argv[2] if len(sys.argv) > 2 else "sistema"
mappa = json.load(open(f'{P}/p5_mappaB.json')); inv = {(v["doc"], v["id"]): o for o, v in mappa.items()}
K = json.load(open(f'{P}/p5_chiave_bancoB_valide.json'))
pac = {}
for v in mappa.values():
    if v["doc"] not in pac:
        pac[v["doc"]] = {a["id"]: a for a in json.load(open(f'{B}/{v["doc"]}/pacchetto.json'))}
def segni(tab): return {e: (Decimal(str(tab[e])) > 0) - (Decimal(str(tab[e])) < 0) for e in ("E", "W1", "W2", "W3") if tab.get(e) is not None}
def voci_rumore(k):
    s = set()
    for r in k.get("rumore", []) or []:
        s |= set(r.get("nodi_cambiati", [])) | ({r["X"]} if r.get("X") else set())
    return s
S = {}
for k in K:
    doc = next(v["doc"] for v in mappa.values() if v["id"] == k["id"]); o = inv[(doc, k["id"])]
    a = pac[doc][k["id"]]; base = {c: v["valore"] for c, v in json.load(open(f'{B}/{doc}/consenso.json')).items()}
    solo_x = dict(base); [solo_x.__setitem__(c, a["tabella"][c]) for c in k["nodi_cambiati"] if c in a["tabella"]]
    s0, s1 = segni(base), segni(solo_x); seg_att = {e for e in s0 if e in s1 and s0[e] != s1[e]}
    r = R.get(o)
    st = S.setdefault(k["strato"], dict(n=0, ok_set=0, ind=0, ind_f=0, dec=0, dec_ok=0, nd=0, sil=0, sa=0, so=0, fa=0,
                                          nd_ded=0, n_ded=0, nd_nonded=0, n_nonded=0, tp=0, fp=0, fn=0, tpc=0, fpc=0, fnc=0, manca=0))
    st["n"] += 1
    if r is None: st["manca"] += 1; continue
    atteso = set() if k["tipo"] == "refuso" else set(k["nodi_cambiati"]) - {k["X"]}
    dato = {c["nodo"] for c in r.get("conseguenze", [])}
    classe_att = {"refuso": "refuso_locale", "propagato": "errore_propagato"}[k["tipo"]]
    st["ok_set"] += atteso == dato; st["ind"] += len(dato); st["ind_f"] += len(dato - atteso)
    astenuto = r.get("classe") == "non_decidibile"
    if astenuto: st["nd"] += 1
    else:
        st["dec"] += 1; st["dec_ok"] += r.get("classe") == classe_att
        st["sil"] += (r.get("classe") != classe_att) or (atteso != dato)
    deduc = not (k["strato"] == "C" or (k["strato"] == "A" and k.get("origine")))
    st["n_ded" if deduc else "n_nonded"] += 1; st["nd_ded" if deduc else "nd_nonded"] += astenuto
    esiti = {x["nodo"] for x in r.get("esiti_legge", [])} | {x["nodo"] for x in r.get("esiti_legge_possibili", [])}
    st["sa"] += len(seg_att); st["so"] += len(seg_att & esiti); st["fa"] += len(esiti - seg_att)
    if k["strato"] in ("B", "C"):
        vere = {k["X"]} | set(k["nodi_cambiati"]) | voci_rumore(k)
        for chiave, (tp, fp, fn) in (("localizzate", ("tp", "fp", "fn")), ("candidate", ("tpc", "fpc", "fnc"))):
            ind = set(r.get("T2", {}).get(chiave, []))
            st[tp] += len(ind & vere); st[fp] += len(ind - vere); st[fn] += len(vere - ind)
pc = lambda a, b: f"{a}/{b} = {a/b:.0%}" if b else f"{a}/0"
print(f"== {nome} — banco B, alterazioni valide {len(K)}")
for s in sorted(S):
    x = S[s]; soglia = s in "ABD"
    E2 = x["ok_set"] / x["n"] if x["n"] else 0; E2b = x["ind_f"] / x["ind"] if x["ind"] else 0
    E3 = x["dec_ok"] / x["dec"] if x["dec"] else 0; ND = x["nd"] / x["n"] if x["n"] else 0; E4b = x["fa"] / x["n"] if x["n"] else 0
    v = lambda c: (" OK" if c else " NO") if soglia else ""
    print(f"-- strato {s}: n {x['n']} (risposte mancanti {x['manca']})")
    print(f"   E2 insieme giusto {pc(x['ok_set'], x['n'])}{v(E2 >= .9)}; indicate a torto {pc(x['ind_f'], x['ind'])}")
    print(f"   E3 classe giusta tra le decise {pc(x['dec_ok'], x['dec'])}{v(E3 >= .9)}; non decidibili {pc(x['nd'], x['n'])}"
          + ((v(ND <= .15)) if s in "BD" else ""))
    print(f"   ERRORE SILENZIOSO {pc(x['sil'], x['n'])}")
    print(f"   astensione: deducibili {pc(x['nd_ded'], x['n_ded'])}, non deducibili {pc(x['nd_nonded'], x['n_nonded'])}")
    print(f"   E4 cambi di segno presi {x['so']}/{x['sa']}" + (v(x['so'] == x['sa']) if x['sa'] else " (nessun caso)")
          + f"; E4b falsi allarmi {pc(x['fa'], x['n'])}{v(E4b <= .05)}")
    if s in "BC":
        print(f"   T2 localizzate: precisione {pc(x['tp'], x['tp']+x['fp'])}, richiamo {pc(x['tp'], x['tp']+x['fn'])}; "
              f"candidate: precisione {pc(x['tpc'], x['tpc']+x['fpc'])}, richiamo {pc(x['tpc'], x['tpc']+x['fnc'])}")
