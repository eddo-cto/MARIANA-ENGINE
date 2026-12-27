import numpy as np, json
rng=np.random.default_rng(3)
def r_pb(x,y):
    x=x-x.mean(); y=y-y.mean(); d=np.sqrt((x*x).sum()*(y*y).sum()); return 0.0 if d==0 else float((x*y).sum()/d)
def perm_p(x,y,B=2000):
    r=abs(r_pb(x,y)); c=0
    for _ in range(B): c+= abs(r_pb(x,rng.permutation(y)))>=r-1e-12
    return (c+1)/(B+1)
res={'C3':{}}
for n in (5,8,12,20,40,100):
    for q in (0.2,0.5):
        for slope in (0.0,0.5,1.0):
            fa_fix=fa_perm=0; R=4000 if slope==0 else 1000; Bp=400 if n<=20 else 200
            for _ in range(R):
                L=rng.lognormal(5,0.6,n); z=(np.log(L)-5)/0.6
                if slope==0: y=(rng.random(n)<q).astype(float)
                else:
                    a=np.log(q/(1-q)); p=1/(1+np.exp(-(a+slope*z))); y=(rng.random(n)<p).astype(float)
                r=r_pb(L,y); fa_fix+= abs(r)>=0.5
                # permutazione a costo ridotto: stima di p con Bp permutazioni
                c=sum(abs(r_pb(L,rng.permutation(y)))>=abs(r)-1e-12 for _ in range(Bp)); fa_perm+= (c+1)/(Bp+1)<0.05
            res['C3'][f'n{n}_q{q}_s{slope}']=dict(fisso=fa_fix/R,permutazione=fa_perm/R)
            print('C3',n,q,slope,round(fa_fix/R,3),round(fa_perm/R,3),flush=True)
res['C4']={}
def modz(v):
    med=np.median(v); mad=np.median(np.abs(v-med)) or 1e-9; return 0.6745*np.abs(v-med)/mad
for n in (10,30,100):
    for dist in ('normale','t3','lognormale'):
        e35=e20=d35=d20=0; R=4000
        for _ in range(R):
            v={'normale':rng.normal(size=n),'t3':rng.standard_t(3,size=n),'lognormale':rng.lognormal(0,1,n)}[dist]; z=modz(v)
            e35+=(z>=3.5).mean(); e20+=(z>=2.0).mean(); d35+=(z>=3.5).any(); d20+=(z>=2.0).any()
        res['C4'][f'n{n}_{dist}']=dict(per_elemento_35=e35/R,per_elemento_20=e20/R,per_insieme_35=d35/R,per_insieme_20=d20/R)
        print('C4',n,dist,{k:round(v,4) for k,v in res['C4'][f'n{n}_{dist}'].items()},flush=True)
json.dump(res,open('c3_c4_esito.json','w'),indent=1)
