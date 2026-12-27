import numpy as np
from gh import *
y=task('orand')
# rete costruita a mano: unita' 0-2 = le tre AND; unita' 3-5 = copie identiche; altre spente
W1=np.zeros((NIN,NH)); b1=np.zeros(NH); W2=np.zeros((NH,1)); b2=np.array([-0.5])
for k,(a,b) in enumerate([(0,1),(2,3),(4,5)]):
    for u in (k,k+3): W1[a,u]=1; W1[b,u]=1; b1[u]=-1
def net(copies):
    w2=np.zeros((NH,1)); w2[0:3]=1.0
    if copies: w2[3:6]=1.0
    return [W1,b1,w2,b2]
for c in (False,True):
    r=analyze(net(c),y,'zero'); print('copie' if c else 'singola', r)
