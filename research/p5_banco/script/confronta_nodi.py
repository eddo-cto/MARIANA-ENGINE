import json, sys
from decimal import Decimal
d = sys.argv[1]
A = json.load(open(f"{d}/out/A.json")); B = json.load(open(f"{d}/out/B.json"))
def val(x):
    try: return Decimal(str(x["valore"])) if x and x.get("valore") not in (None, "") else None
    except Exception: return "ILLEGGIBILE"
conc, dis, solo = {}, [], []
for k in sorted(set(A) | set(B)):
    a, b = val(A.get(k)), val(B.get(k))
    if a is None and b is None: continue
    if a is not None and a == b: conc[k] = {"valore": str(a), "pagina_A": (A[k] or {}).get("pagina"), "pagina_B": (B[k] or {}).get("pagina")}
    elif a is None or b is None: solo.append((k, str(a), str(b)))
    else: dis.append((k, str(a), str(b), (A[k] or {}).get("pagina"), (B[k] or {}).get("pagina")))
json.dump(conc, open(f"{d}/consenso.json", "w"), indent=1)
print(f"{d[-8:]}: concordi {len(conc)}, discordi {len(dis)}, uno solo {len(solo)}")
for x in dis: print("  DIS", x)
for x in solo: print("  SOLO", x)
