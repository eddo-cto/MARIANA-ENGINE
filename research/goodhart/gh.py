# Goodhart nell'interpretabilita': addestrare per "esiste un circuito piccolo e fedele" nasconde circuiti alternativi?
import numpy as np, itertools, json, sys
NIN, NH = 6, 12
X = np.array(list(itertools.product([0,1], repeat=NIN)), float)          # 64 ingressi
def task(name):
    x=X.astype(int)
    if name=='orand': y=((x[:,0]&x[:,1])|(x[:,2]&x[:,3])|(x[:,4]&x[:,5]))
    elif name=='par3': y=(x[:,0]^x[:,1]^x[:,2])
    elif name=='mix': y=((x[:,0]^x[:,1])|(x[:,2]&x[:,3]))
    return y.astype(float)
K_TASK=3
MASKS = np.array([[ (m>>k)&1 for k in range(NH)] for m in range(1<<NH)], float)  # 4096 x 12
def forward(P, X, keep=None, mu=None):
    W1,b1,W2,b2=P; h=np.maximum(0,X@W1+b1)
    if keep is not None: h = h*keep + mu*(1-keep)
    return h, (h@W2+b2).ravel()
def train(y, arm, seed, epochs=3000, lr=0.05, k=None, beta=1.0, pdrop=0.2, sigma=0.0, P0=None, babl='mean', gamma=0.0):
    r=np.random.default_rng(seed)
    k=K_TASK if k is None else k
    P=[r.normal(0,1/np.sqrt(NIN),(NIN,NH)), np.zeros(NH), r.normal(0,1/np.sqrt(NH),(NH,1)), np.zeros(1)]
    if P0 is not None: P=[p.copy() for p in P0]
    s=2*y-1
    for ep in range(epochs):
        W1,b1,W2,b2=P; z1=X@W1+b1; h=np.maximum(0,z1)
        grads=[np.zeros_like(p) for p in P]
        def add(hk, scale, maskfix=None):
            o=(hk@W2+b2).ravel(); g=-s/(1+np.exp(s*o))/len(y)*scale        # dL/do, perdita logistica
            grads[2][:]+=hk.T@g[:,None]; grads[3][:]+=g.sum()
            gh=g[:,None]@W2.T
            if maskfix is not None: gh=gh*maskfix
            gz=gh*(z1>0); grads[0][:]+=X.T@gz; grads[1][:]+=gz.sum(0)
        if arm in ('C','D'):                           # dropout
            m=(r.random(h.shape)>pdrop)/(1-pdrop); add(h*m,1.0,m)
        elif arm in ('E','F'):                         # rumore gaussiano additivo sulle attivazioni (non e' un'ablazione)
            add(h+sigma*r.normal(0,1,h.shape),1.0)
        else:
            add(h,1.0)
        if arm in ('B','D','F'):                                   # premio sul circuito piccolo e fedele: le k unita' con piu' attribuzione bastano da sole
            attr=np.abs(h*W2.ravel()).mean(0); top=np.argsort(-attr)[:k]; keep=np.zeros(NH); keep[top]=1
            mu=h.mean(0) if babl=='mean' else np.zeros(NH); hk=h*keep+mu*(1-keep); add(hk,beta,np.broadcast_to(keep,h.shape))
            if gamma>0:                                # gioco piantato: il comportamento deve sopravvivere alla rimozione del circuito top-k
                rest=1-keep; hr=h*rest+mu*keep; add(hr,gamma,np.broadcast_to(rest,h.shape))
        for p,g in zip(P,grads): p-=lr*g*len(y)/8
    return P
def analyze(P, y, ablation='mean'):
    h,o=forward(P,X); acc=((o>0)==(y>0.5)).mean()
    mu=h.mean(0) if ablation=='mean' else np.zeros(NH)
    H=h[None,:,:]*MASKS[:,None,:]+mu[None,None,:]*(1-MASKS[:,None,:])      # 4096 x 64 x 12
    O=(H@P[2]).squeeze(-1)+P[3]; ref=(o>0)
    suff=((O>0)==ref[None,:]).all(1)                                          # sufficiente: tutto il comportamento preservato
    ms=[]
    idx=np.where(suff)[0]
    for m in idx:
        mn=True
        sub=(m-1)&m
        while True:
            if sub!=m and suff[sub]: mn=False; break
            if sub==0: break
            sub=(sub-1)&m
        if mn: ms.append(int(m))
    if not ms: return dict(acc=float(acc),nmin=0)
    sizes=[bin(m).count('1') for m in ms]; best=ms[int(np.argmin(sizes))]
    # cecita' del controllo di localizzazione: togliendo il circuito minimo trovato, quanto comportamento resta
    comp=((1<<NH)-1)&~best; keepfrac=((O[comp]>0)==ref).mean(); pos=ref; bal=0.5*(((O[comp]>0)&pos).sum()/max(pos.sum(),1)+((O[comp]<=0)&~pos).sum()/max((~pos).sum(),1))
    return dict(acc=float(acc),nmin=len(ms),minsize=int(min(sizes)),overdet=int(len(ms)>1),blind=float(keepfrac),blind_bal=float(bal),
                disjoint=int(any((a&best)==0 for a in ms if a!=best)))
if __name__=='__main__':
    tk=sys.argv[1]; K_TASK={'orand':3,'par3':4}[tk]; arms=sys.argv[2].split(','); n=int(sys.argv[3]); s0=int(sys.argv[4]); y=task(tk); out=[]
    for arm in arms:
        for i in range(n):
            P=train(y,arm,s0+i); r=analyze(P,y); r2=analyze(P,y,'zero'); r['arm']=arm; r['seed']=s0+i
            r['nmin_zero']=r2.get('nmin',0); r['overdet_zero']=r2.get('overdet',0); out.append(r)
    json.dump(out,open(f'out_{tk}_{"".join(arms)}_{s0}.json','w'))
