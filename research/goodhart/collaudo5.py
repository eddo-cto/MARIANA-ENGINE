import numpy as np, gh
from gh5 import scores
y=gh.task('orand')
W1=np.zeros((6,12)); b1=np.zeros(12); b2=np.array([-0.5])
for k,(a,b) in enumerate([(0,1),(2,3),(4,5)]):
    for u in (k,k+3): W1[a,u]=1; W1[b,u]=1; b1[u]=-1
for copies in (False,True):
    w2=np.zeros((12,1)); w2[0:3]=1.0
    if copies: w2[3:6]=1.0
    print('copie' if copies else 'singola', scores([W1,b1,w2,b2],y,3,'zero'), scores([W1,b1,w2,b2],y,3,'mean'))
