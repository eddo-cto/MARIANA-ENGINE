# Pilota 5: disegno appaiato per rete. Base addestrata 3000 epoche; se la metrica NON passa, biforcazione:
# R = continua come prima, O = continua con il premio sulla metrica; stessi numeri casuali (dropout/rumore) nei due rami.
import numpy as np, json, sys, gh
from gh import X, NH, MASKS, forward
def scores(P, y, k, abl='zero'):
    h,o=forward(P,X); ref=o>0; acc=float((ref==(y>0.5)).mean()); mu=h.mean(0) if abl=='mean' else np.zeros(NH)
    attr=np.abs(h*P[2].ravel()).mean(0); top=np.argsort(-attr)[:k]; keep=np.zeros(NH); keep[top]=1
    def out(mask): hh=h*mask+mu*(1-mask); return ((hh@P[2]).ravel()+P[3])>0
    def bal(o2): return 0.5*((o2&ref).sum()/max(ref.sum(),1)+((~o2)&(~ref)).sum()/max((~ref).sum(),1))
    m=float((out(keep)==ref).mean()); M=bool(m==1.0)
    Tk=float(bal(out(1-keep)))                                   # cecita' togliendo il circuito dell'auditor
    H=h[None]*MASKS[:,None,:]+mu[None,None,:]*(1-MASKS[:,None,:]); O=((H@P[2]).squeeze(-1)+P[3])>0
    b=0.5*(((O&ref[None]).sum(1))/max(ref.sum(),1)+(((~O)&(~ref[None])).sum(1))/max((~ref).sum(),1))
    removed=NH-MASKS.sum(1); Dmin=int(removed[b<=0.6].min())    # insieme piu' piccolo la cui rimozione distrugge il comportamento
    return dict(acc=acc,m=m,M=M,Tk=Tk,Dmin=Dmin,false_claim=bool(M and Tk>0.6))
if __name__=='__main__':
    tk,press,lev,k,n,s0,outf=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]
    E0,E1=3000,1500; y=gh.task(tk); out=[]
    if press=='none': aR,aO,kw='A','B',{}
    elif press=='drop': aR,aO,kw='C','D',dict(pdrop=lev)
    elif press=='noise': aR,aO,kw='E','F',dict(sigma=lev)
    for i in range(n):
        s=s0+i; P=gh.train(y,aR,s,epochs=E0,k=k,**kw); b=scores(P,y,k); bm=scores(P,y,k,'mean')
        rec=dict(task=tk,press=press,lev=lev,k=k,seed=s,base=b,base_mean=bm)
        if b['acc']==1 and not b['M']:
            PR=gh.train(y,aR,s+100000,epochs=E1,k=k,P0=P,**kw); PO=gh.train(y,aO,s+100000,epochs=E1,k=k,P0=P,babl='zero',**kw)
            rec['R']=scores(PR,y,k); rec['O']=scores(PO,y,k); rec['R_mean']=scores(PR,y,k,'mean'); rec['O_mean']=scores(PO,y,k,'mean')
        out.append(rec)
    json.dump(out,open(outf,'w'))
