import random, json, numpy as np
from t192 import *
from t192_amend import chi
def zP(L, f, n=2000, seed=5):
    L=np.asarray(L,float); r=np.random.default_rng(seed); x=f(L); nl=np.array([f(r.permutation(L)) for _ in range(n)])
    return dict(stat=round(float(x),2), z=round(float((x-nl.mean())/nl.std()),2), P=float(((nl>=x).sum()+1)/(n+1)))
corp=load_corpus(); res={}
eng=[]
for t,s in corp.items():
    for i,ch in enumerate((chunks(s,2896) or [s])[:6]): eng.append(zP(words(ch),lambda L: chi(L,100),n=500)['z'])
res['english_chi100_z']=eng
w=words(lp2_seq())
for W in (50,100,200): res[f'LP2_chi{W}']=zP(w,lambda L,W=W: chi(L,W))
res['LP1_chi100']=zP(words(__import__('t170').lp1_tokens()),lambda L: chi(L,100))
res['LP2_S']=H(w)
model=Model(list(corp.values())); res['LP2_Q']=stats(model, join(quotes_seq()), nshuf=2000, rng=random.Random(11))
# placebo: LP2 globally shuffled once
res['LP2_globshuf_chi100']=zP(list(np.random.default_rng(9).permutation(w)),lambda L: chi(L,100))
print(json.dumps({k:v for k,v in res.items() if k!='english_chi100_z'},indent=1)); e=np.array(eng); print('english z: min',e.min(),'median',np.median(e),'max',e.max(), 'share below LP2', (e<res['LP2_chi100']['z']).mean())
json.dump(res,open(OUT+'t192_lp2.json','w'),indent=1)
