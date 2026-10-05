import numpy as np, pandas as pd, random, json
from t170 import *
corp = load_corpus()
w = pd.read_csv(ROOT + 'atomic/words.csv').sort_values('word_gid')
def seq_from(ww):
    out, prev = [B], None
    for L, cg in zip(ww.length, ww.clause_gid):
        if prev is not None and cg != prev and out[-1] != B: out.append(B)
        out.append(tok(L)); prev = cg
    if out[-1] != B: out.append(B)
    return out
def disp(cls, minlen=3):
    # between-clause variance of mean word length (clauses with >= minlen words), plus share of 1-letter words variance
    cl=[c for c in cls if len(c)>=minlen]
    means=np.array([np.mean(c) for c in cl]); n1=np.array([sum(x==1 for x in c)/len(c) for c in cl])
    return means.var(), n1.var()
def test(s, k=1000):
    cls=[c for c in clauses(s) if c]; sizes=[len(c) for c in cls]; allw=[x for c in cls for x in c]
    v,v1=disp(cls); r=random.Random(9); nv=[];nv1=[]
    for _ in range(k):
        p=r.sample(allw,len(allw)); i=0; cc=[]
        for z in sizes: cc.append(p[i:i+z]); i+=z
        a,b=disp(cc); nv.append(a); nv1.append(b)
    nv=np.array(nv); nv1=np.array(nv1)
    return dict(n_clauses=len(cls), med_clause=float(np.median(sizes)), var=round(v,4), null=round(nv.mean(),4), z=round((v-nv.mean())/nv.std(),2), P=float(((nv>=v).sum()+1)/(k+1)),
                z_n1=round((v1-nv1.mean())/nv1.std(),2))
rows={'LP2':seq_from(w[(w.page_start>=15)&(~w.solved)]), 'LP1cipher':seq_from(w[w.solved&(w.page_start<=14)])}
for t in ('sherlock','emerson','kybalion','discordia','pride','mobydick','mabinogion'): rows[t]=chunks(corp[t],2896)[2]
res={k:test(s) for k,s in rows.items()}
for k,v in res.items(): print(k,v)
# page-level / segment-level dispersion in LP2 (blocks of words)
lp2=w[(w.page_start>=15)&(~w.solved)]
for unit in ('page_start','segment'):
    g=lp2.groupby(unit).length; m=g.mean(); n=g.size(); L=lp2.length.values
    stat=float(((m-L.mean())**2*n).sum()); r=random.Random(2); ns=[]
    for _ in range(2000):
        p=np.array(r.sample(list(L),len(L))); i=0; s=0
        for z in n: s+=z*(p[i:i+z].mean()-L.mean())**2; i+=z
        ns.append(s)
    ns=np.array(ns); res['LP2_'+unit]=dict(stat=stat, null=float(ns.mean()), z=float((stat-ns.mean())/ns.std()), P=float(((ns>=stat).sum()+1)/2001)); print(unit, res['LP2_'+unit])
json.dump(res, open(ROOT+'lp2-structure/results/t170_diag_dispersion.json','w'), indent=1)
