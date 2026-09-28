# T66: bare numbers of the KNOW THIS squares as GP sums of printed solved words/phrases (see PREREG)
import json,numpy as np
from gp import *
rng=np.random.default_rng(1311)
seq=json.load(open('../results/solved_seq.json'))
PRA=np.array(PR)
clauses=[];cl=[];w=[]
for x in seq:
    if isinstance(x,int): w.append(x); continue
    if w: cl.append(tuple(w)); w=[]
    if x in '.&$%' and cl: clauses.append(cl); cl=[]
words={}
for c in clauses:
    for t in c: words[t]=int(PRA[list(t)].sum())
phr={}
for c in clauses:
    for i in range(len(c)):
        for L in range(2,7):
            if i+L<=len(c):
                s=sum(words[t] for t in c[i:i+L]); phr.setdefault(s,' '.join(lat(t) for t in c[i:i+L]))
wsums={}
for t,s in words.items(): wsums.setdefault(s,[]).append(lat(t))
A=[272,138,131,151,18]
B=[434,1311,312,278,966,204,812,934,280,1071,626,620,809]
def hitsA(T): return sum(1 for x in T if x in wsums)
def hitsB(T): return sum(1 for x in T if x in wsums or x in phr)
def rset(T):
    out=[]
    for x in T:
        c=int(rng.integers(int(x*0.9),int(x*1.1)+1))
        if c%2!=x%2: c+=1
        out.append(c)
    return out
res={}
for nm,T,f in (('A_p3_bare',A,hitsA),('B_p14',B,hitsB)):
    o=f(T); nl=np.array([f(rset(T)) for _ in range(10000)])
    res[nm]=dict(obs=o,n=len(T),null_mean=round(float(nl.mean()),2),null_sd=round(float(nl.std()),2),P=float((1+(nl>=o).sum())/10001))
res['A_matches']={x:wsums.get(x,[]) for x in A}
res['B_matches']={x:(wsums.get(x,[]),phr.get(x)) for x in B}
res['vocab_words']=len(words); res['phrase_sums']=len(phr)
json.dump(res,open('../results/t66.json','w'),indent=1); print(json.dumps(res,indent=1))
