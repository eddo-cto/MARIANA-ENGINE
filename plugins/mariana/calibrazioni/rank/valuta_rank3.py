"""rank3: confronto deterministico valore/verita per i numeri; pacchetto cieco per il giudice sugli altri tipi; kappa."""
import json, re, sys, math, collections, urllib.parse
R="/home/claude/rank3"; P="/home/claude/privato/rank3"
D={x["id"]:x for x in json.load(open(f"{R}/domande.json"))}
T={x["id"]:x for x in json.load(open(f"{P}/verita.json"))}
V={x["id"]:x for x in json.load(open(f"{P}/verifica_verita.json"))}
ESCLUSE=set(json.load(open("/home/claude/privato/rank3/escluse.json"))) if __import__("os").path.exists("/home/claude/privato/rank3/escluse.json") else set()
def num(s):
    s=str(s or "").replace("\u2212","-")
    m=re.findall(r"-?\d[\d.,]*", s)
    out=[]
    for x in m:
        x=x.rstrip(".,")
        if re.fullmatch(r"-?\d{1,3}(\.\d{3})+", x): x=x.replace(".","")
        x=x.replace(",",".") if x.count(",")==1 and "." not in x else x.replace(",","")
        try: out.append(float(x))
        except: pass
    return out
def mezza_unita(v):
    s=repr(float(v)); d=len(s.split(".")[1].rstrip("0")) if "." in s else 0
    return 0.5*10**(-d)
coppie=[]; memoria=[]
for k in range(1,7):
    for q in json.load(open(f"{R}/oracolo_{k}.json")):
        i=q["id"].replace("Q","T"); tv=T[i]; tipo=D[i]["tipo"]
        ver=V.get(i,{}).get("risposta_verificata") or tv["risposta"]
        m=(q.get("memoria") or {}).get("risposta")
        if m not in (None,"","null"): memoria.append(dict(id=i,tipo=tipo,valore=str(m),verita=str(ver)))
        for n,f in enumerate(q.get("fonti") or []):
            coppie.append(dict(id=f"{q['id']}-{n}",q=i,tipo=tipo,valore=str(f.get("valore")),verita=str(ver),
                               vnum=tv.get("valore_numerico"),unita=D[i].get("unita"),settore=D[i].get("settore"),dominio=urllib.parse.urlparse(f.get("url") or "").netloc))
SCALA={"miliard":1e9,"billion":1e9,"bn":1e9,"milion":1e6,"million":1e6,"mln":1e6,"mila":1e3,"thousand":1e3}
def scala(s, unita_verita):
    s=s.lower(); f=1.0
    for k,v in SCALA.items():
        if k in s: f=v; break
    g=1.0
    for k,v in SCALA.items():
        if k in (unita_verita or "").lower(): g=v; break
    return f/g
def decimali(txt):
    m=re.search(r"\d[\d.,]*", txt); 
    if not m: return 0
    t=m.group(0).rstrip(".,")
    if re.fullmatch(r"\d{1,3}(\.\d{3})+", t): return 0
    sep="," if ("," in t and "." not in t) else "."
    return len(t.split(sep)[1]) if sep in t and not re.fullmatch(r"\d{1,3}(,\d{3})+", t) else 0
def esito_num(c):
    """Corretto in rank3 (prima dei dati): converte le unità e accetta un valore arrotondato coerente con la verità."""
    if c["vnum"] is None: return None
    t=float(c["vnum"]); vs=num(c["valore"])
    if not vs: return "non_confrontabile"
    k=scala(c["valore"], c.get("unita") or c["verita"]); d=decimali(c["valore"])
    for v in vs:
        v2=v*k; tol=max(mezza_unita(t), 0.5*10**(-d)*k)
        if abs(v2-t)<=tol+1e-9: return "giusto"
    return "sbagliato"
pacchetto=[]
for c in coppie:
    c["esito"]=esito_num(c) if c["tipo"]=="numero" else None
    if c["esito"] in (None,"non_confrontabile"): pacchetto.append(dict(id=c["id"],domanda=D[c["q"]]["domanda"],valore=c["valore"],verita=c["verita"]))
for j,m in enumerate(memoria): pacchetto.append(dict(id=f"MEM-{m['id']}",domanda=D[m["id"]]["domanda"],valore=m["valore"],verita=m["verita"]))
json.dump(coppie,open(f"{P}/coppie.json","w"),indent=1,ensure_ascii=False)
json.dump(pacchetto,open(f"{P}/pacchetto_giudice.json","w"),indent=1,ensure_ascii=False)
if len(sys.argv)<2: print("coppie",len(coppie),"memoria",len(memoria),"al giudice",len(pacchetto)); sys.exit()
G=json.load(open(sys.argv[1]))
for c in coppie:
    if c["esito"] in (None,"non_confrontabile"): c["esito"]=G.get(c["id"],{}).get("esito","non_giudicato")
C1={x["id"]:x for x in json.load(open(f"{R}/codifica_1.json"))}; C2={x["id"]:x for x in json.load(open(f"{R}/codifica_2.json"))}
def kappa(ax):
    ids=[i for i in C1 if i in C2]; a=[C1[i][ax] for i in ids]; b=[C2[i][ax] for i in ids]
    po=sum(x==y for x,y in zip(a,b))/len(ids); ca=collections.Counter(a); cb=collections.Counter(b)
    pe=sum(ca[k]*cb[k] for k in set(a)|set(b))/len(ids)**2
    return round(po,3), round((po-pe)/(1-pe),3) if pe<1 else None
def wilson(e,n):
    if n==0: return None
    p=e/n; z=1.96; d=1+z*z/n; c=p+z*z/(2*n); r=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))
    return [round(p,3), round((c-r)/d,3), round((c+r)/d,3)]
out=dict(kappa={ax:kappa(ax) for ax in "AHV"})
val=[c for c in coppie if c["q"] not in ESCLUSE and c["esito"] in ("giusto","sbagliato")]
for cod,CC in (("cod1",C1),("cod2",C2)):
    for ax in "AH":
        g=collections.defaultdict(lambda:[0,0])
        for c in val:
            k=CC.get(c["id"],{}).get(ax,"?"); g[k][1]+=1; g[k][0]+=c["esito"]=="sbagliato"
        out[f"errore_{cod}_{ax}"]={k:dict(n=v[1],errori=v[0],tasso_IC95=wilson(v[0],v[1]),stimata=v[1]>=30) for k,v in sorted(g.items())}
# corroborazione: quante altre fonti di dominio diverso danno lo stesso esito
mem=[G.get(f"MEM-{m['id']}",{}).get("esito") for m in memoria if m["id"] not in ESCLUSE]
out["memoria_H9"]=dict(n=len([x for x in mem if x in ("giusto","sbagliato")]),errori=mem.count("sbagliato"),tasso_IC95=wilson(mem.count("sbagliato"),len([x for x in mem if x in ("giusto","sbagliato")])))
out["coppie_valide"]=len(val); out["errori_totali"]=sum(c["esito"]=="sbagliato" for c in val)
g=collections.defaultdict(lambda:[0,0])
for c in val: g[c.get("settore")][1]+=1; g[c.get("settore")][0]+=c["esito"]=="sbagliato"
out["errore_per_settore"]={k:dict(n=v[1],errori=v[0],tasso_IC95=wilson(v[0],v[1])) for k,v in g.items()}
out["incompleti"]=sum(c["esito"]=="incompleto" for c in coppie)
out["sensibilita_incompleto_come_sbagliato"]=sum(c["esito"] in ("sbagliato","incompleto") for c in coppie if c["q"] not in ESCLUSE)
out["kappa_V_soglia_0_6"]=out["kappa"]["V"][1] is not None and out["kappa"]["V"][1]>=0.6
json.dump(dict(sintesi=out,coppie=coppie),open(f"{P}/esito_rank3.json","w"),indent=1,ensure_ascii=False)
print(json.dumps(out,indent=1,ensure_ascii=False))
