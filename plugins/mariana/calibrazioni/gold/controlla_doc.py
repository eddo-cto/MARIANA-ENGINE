"""Ricontrollo indipendente delle etichette: rilegge ogni nota e ricalcola ogni affermazione dal testo."""
import re, json, glob, sys
def n(s): return float(s.replace(".", "").replace(",", "."))
def incoerenze(t):
    rows = re.findall(r"\| (\d{4}) \| ([\d.]+) \| ([\d.,]+) \|", t); P = {int(a): n(b) for a, b, _ in rows}; G = {int(a): n(c) for a, _, c in rows}
    out = []
    m = re.search(r"passata da ([\d.]+) a ([\d.]+) abitanti, con una variazione del (-?[\d.,]+)%", t)
    if n(m.group(1)) != P[2000] or n(m.group(2)) != P[2020]: out.append("andamento_valori")
    if abs((P[2020]-P[2000])/P[2000]*100 - n(m.group(3))) > 0.051: out.append("variazione")
    m = re.search(r"medio dei cinque anni rilevati è di ([\d.,]+) miliardi", t)
    if abs(sum(G.values())/5 - n(m.group(1))) > 0.051: out.append("media")
    m = re.search(r"Con un PIL di ([\d.,]+) miliardi di dollari e ([\d.]+) abitanti, il PIL pro capite del 2020 è di ([\d.]+) dollari", t)
    if n(m.group(1)) != G[2020] or n(m.group(2)) != P[2020]: out.append("indicatori_valori")
    if abs(G[2020]*1e9/P[2020] - n(m.group(3))) > 0.51: out.append("procapite")
    m = re.search(r"conta ([\d.]+) abitanti", t)
    if n(m.group(1)) != P[2020]: out.append("contraddizione")
    Y = sorted(G); cali = [(a, b) for a, b in zip(Y, Y[1:]) if G[b] < G[a]]
    m = re.search(r"Nel periodo, (.+?)\.\n", t).group(1)
    dette = re.findall(r"tra il (\d{4}) e il (\d{4})", m) if "diminuito" in m else []
    if [(int(a), int(b)) for a, b in dette] != cali: out.append("tendenza")
    return out
K = json.load(open(sys.argv[1])); ok = 0
for f in sorted(glob.glob(sys.argv[2] + "/*.md")):
    i = f.split("/")[-1][:-3]; inc = incoerenze(open(f).read()); k = K[i]
    atteso = [] if k["etichetta"] == "coerente" else [k["tipo"]]
    if inc == atteso: ok += 1
    else: print("DISACCORDO", i, inc, atteso)
print(f"etichette confermate {ok}/{len(K)}")
