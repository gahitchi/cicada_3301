"""Amendment 1 search for a more powerful heterogeneity statistic, English only (LP2 not read)."""
import sys, random, numpy as np
from t192 import *
def chi(L, W, K=10):
    n=len(L)//W; b=np.minimum(L[:n*W].reshape(n,W),K)
    t=np.stack([(b==k).sum(1) for k in range(1,K+1)],1).astype(float)
    e=t.sum(1,keepdims=True)*t.sum(0,keepdims=True)/t.sum()
    return ((t-e)**2/np.maximum(e,1e-9)).sum()
def acf(L, lags=range(2,201)):
    x=L-L.mean(); v=(x*x).mean()
    return sum((x[:-k]*x[k:]).mean()/v for k in lags)
STATS={f'chi{W}':(lambda L,W=W: chi(L,W)) for W in (25,50,100,200)}
STATS['acf2_200']=acf; STATS['acf2_50']=lambda L: acf(L,range(2,51)); STATS['acf10_400']=lambda L: acf(L,range(10,401))
STATS['var100']=lambda L: feats(L,100)[0]; STATS['var200']=lambda L: feats(L,200)[0]
def P(L,f,n=500,seed=1):
    L=np.asarray(L,float); r=np.random.default_rng(seed); x=f(L); nl=np.array([f(r.permutation(L)) for _ in range(n)])
    return ((nl>=x).sum()+1)/(n+1)
if __name__=="__main__":
    corp=load_corpus(); rng=random.Random(7); out={k:[0,0,0] for k in STATS}; N=0
    for t,s in corp.items():
        for i,ch in enumerate((chunks(s,2896) or [s])[:6]):
            w=words(ch); g=rng.sample(w,len(w)); c=shuffle_clauses(ch,rng); N+=1
            for k,f in STATS.items():
                out[k][0]+=P(w,f)<0.01; out[k][1]+=P(c,f)<0.01; out[k][2]+=P(g,f)<0.01
    print(N); [print(k,v) for k,v in out.items()]
