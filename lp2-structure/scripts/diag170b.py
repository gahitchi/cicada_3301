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
def feats(s):
    cls=[c for c in clauses(s) if c]
    fin1=sum(c[-1]==1 for c in cls); ini1=sum(c[0]==1 for c in cls)
    adj11=sum(1 for c in cls for a,b in zip(c[:-1],c[1:]) if a==1 and b==1)
    n1=sum(x==1 for c in cls for x in c)
    after1=[b for c in cls for a,b in zip(c[:-1],c[1:]) if a==1]
    return dict(n1=n1, final1=fin1, initial1=ini1, adj11=adj11, mean_after1=float(np.mean(after1)),
                first_len=float(np.mean([c[0] for c in cls])), last_len=float(np.mean([c[-1] for c in cls])),
                mean_len=float(np.mean([x for c in cls for x in c])))
def null(s,k=1000):
    cls=clauses(s); r=random.Random(3); return [feats(join([r.sample(c,len(c)) for c in cls])) for _ in range(k)]
rows={}
lp2=seq_from(w[(w.page_start>=15)&(~w.solved)]); rows['LP2']=lp2
rows['LP1cipher']=seq_from(w[w.solved&(w.page_start<=14)])
for t in ('sherlock','emerson','kybalion','discordia','pride'): rows[t]=chunks(corp[t],2896)[1]
res={}
for k,s in rows.items():
    f=feats(s); nl=null(s,500); out={}
    for key,v in f.items():
        a=np.array([x[key] for x in nl]); out[key]=(round(v,3), round(float(a.mean()),3), round(float((v-a.mean())/(a.std()+1e-9)),2))
    res[k]=out; print(k, out)
json.dump(res, open(ROOT+'lp2-structure/results/t170_diag_readable.json','w'), indent=1)
