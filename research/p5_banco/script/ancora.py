import json, sys, re, subprocess
sys.path.insert(0, '/home/claude/mariana-engine/plugins/mariana')
from mariana.conseguenze import verifica
d = sys.argv[1]; C = json.load(open(f"{d}/consenso.json"))
def it(v):
    s = f"{abs(float(v)):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return s
pag_ok = 0; img = []
for k, x in C.items():
    p = x["pagina_A"]
    try: t = subprocess.run(["pdftotext", "-layout", "-f", str(p), "-l", str(p), f"{d}/documento.pdf", "-"], capture_output=True, text=True).stdout
    except Exception: t = ""
    if it(x["valore"]) in t: pag_ok += 1
    else: img.append(k)
r = verifica({k: x["valore"] for k, x in C.items()})
st = {}
for i, v in r.items(): st.setdefault(v["stato"], []).append(i)
print(f"{d[-8:]}: nel testo della pagina {pag_ok}/{len(C)}; non trovati nel testo (immagine o pagina diversa): {img}")
print("   identità:", {s: v for s, v in st.items()})
for i, v in r.items():
    if v["stato"] == "rotta": print("   ROTTA", i, v["differenza"])
