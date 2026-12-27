# Sviluppo pilota 5: SOLO quota di basi che falliscono M (zero), accuratezza, e quota di rami O che raggiungono M. Mai Tk, Dmin, false_claim.
import sys, json, subprocess
tk,k=sys.argv[1],int(sys.argv[2]); out={}
for press,lev in (('none',0.0),('drop',0.2),('noise',0.3)):
    f=f'dev5_{tk}_{press}.json'
    subprocess.run(['python3','gh5.py',tk,press,str(lev),str(k),'30','400',f],check=True)
    R=json.load(open(f)); br=[r for r in R if 'O' in r]
    out[press]=dict(basi=len(R),biforcate=len(br),O_M=sum(r['O']['M'] for r in br),R_M=sum(r['R']['M'] for r in br),O_acc=sum(r['O']['acc']==1 for r in br),R_acc=sum(r['R']['acc']==1 for r in br))
print(tk,json.dumps(out))
