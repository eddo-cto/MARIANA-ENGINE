"""Ricontrollo indipendente di golddoc2: rilegge il testo, ricava ogni indicatore dalle frasi e ricalcola l'intervallo
ammesso dalla tabella arrotondata (spigoli), senza usare il generatore."""
import re, json, glob, sys, itertools
def n(s): return float(s.replace(".", "").replace(",", "."))
PAT = {
 "var_pop": r"(?:popolazione è variata del|abitanti risultano variati del|complessiva tra inizio e fine periodo è del) (-?[\d.,]+)%",
 "molt_pil": r"(?:si è moltiplicato per|Il PIL del 2020 vale) ([\d.,]+)",
 "pc_2020": r"(?:pro capite del 2020 risulta di|corrisponde in media a) ([\d.]+) dollari",
 "pc_2010": r"(?:PIL pro capite era di|pro capite del 2010 si attesta a) ([\d.]+) dollari",
 "cagr_pil": r"(?:2000-2020 è del|cresciuto del) (-?[\d.,]+)%",
 "diff_pop": r"(?:è aumentata di|aggiunge) (-?[\d.]+) mila",
}
DEC = dict(var_pop=1, molt_pil=2, pc_2020=0, pc_2010=0, cagr_pil=1, diff_pop=0)
F = {"var_pop": (lambda P, G: (P[2020]-P[2000])/P[2000]*100, [("P",2000),("P",2020)]),
     "molt_pil": (lambda P, G: G[2020]/G[2000], [("G",2000),("G",2020)]),
     "pc_2020": (lambda P, G: G[2020]*1000/P[2020], [("G",2020),("P",2020)]),
     "pc_2010": (lambda P, G: G[2010]*1000/P[2010], [("G",2010),("P",2010)]),
     "cagr_pil": (lambda P, G: ((G[2020]/G[2000])**(1/20)-1)*100, [("G",2000),("G",2020)]),
     "diff_pop": (lambda P, G: (P[2010]-P[2005])*1000, [("P",2005),("P",2010)])}
K = json.load(open(sys.argv[1])); ok = 0
for f in sorted(glob.glob(sys.argv[2] + "/*.md")):
    t = open(f).read(); i = f.split("/")[-1][:-3]
    rows = re.findall(r"\| (\d{4}) \| ([\d.,]+) \| ([\d.,]+) \|", t); P = {int(a): n(b) for a, b, _ in rows}; G = {int(a): n(c) for a, _, c in rows}
    bad = []
    for k, p in PAT.items():
        m = re.search(p, t)
        if not m: continue
        v = n(m.group(1)); h = 0.5*10**(-DEC[k]); fn, vs = F[k]; vals = []
        for s in itertools.product((-1, 1), repeat=2):
            P2, G2 = dict(P), dict(G)
            for (x, y), sg in zip(vs, s):
                if x == "P": P2[y] += sg*0.005
                else: G2[y] += sg*0.05
            vals.append(fn(P2, G2))
        if not (v + h >= min(vals) and v - h <= max(vals)): bad.append(k)
    atteso = [] if K[i]["etichetta"] == "coerente" else [K[i]["bersaglio"]]
    if bad == atteso: ok += 1
    else: print("DISACCORDO", i, bad, atteso)
print(f"etichette confermate {ok}/{len(K)}")
