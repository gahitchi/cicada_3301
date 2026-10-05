import t170, numpy as np, pandas as pd, random, json
from t170 import *
corp = load_corpus(); m = Model(list(corp.values()))
w = pd.read_csv(ROOT + 'atomic/words.csv').sort_values('word_gid')
def seq_from(ww):
    out, prev = [B], None
    for L, cg in zip(ww.length, ww.clause_gid):
        if prev is not None and cg != prev and out[-1] != B: out.append(B)
        out.append(tok(L)); prev = cg
    if out[-1] != B: out.append(B)
    return out
def mi(seq):
    a=[t for t in seq]; pairs=[(x,y) for x,y in zip(a[:-1],a[1:]) if x!=B and y!=B]
    from collections import Counter
    c=Counter(pairs); n=len(pairs); cx=Counter(p[0] for p in pairs); cy=Counter(p[1] for p in pairs)
    return sum(v/n*np.log(v*n/(cx[x]*cy[y])) for (x,y),v in c.items())
def mi_null(seq, k=300):
    cls=clauses(seq); r=random.Random(5); return np.array([mi(join([r.sample(c,len(c)) for c in cls])) for _ in range(k)])
out={}
lp1 = w[w.solved & (w.page_start<=14)]
s=seq_from(lp1); st=stats(m,s,300); out['LP1_cipher_words_GPlengths']=st
s=seq_from(w[w.solved & (w.page_start>=71)]); out['LP2_solved_p71_72']=stats(m,s,300)
lp2 = w[(w.page_start>=15)&(~w.solved)]
s2=seq_from(lp2)
for name,s in [('LP2',s2),('LP1cipher',seq_from(lp1)),('sherlock0',chunks(corp['sherlock'],2896)[0]),('emerson0',chunks(corp['emerson'],2896)[0])]:
    nl=mi_null(s); v=mi(s); out['MI_'+name]=dict(mi=v, null_mean=nl.mean(), z=(v-nl.mean())/nl.std(), P=float(((nl>=v).sum()+1)/(len(nl)+1)))
for seg, g in lp2.groupby('segment'):
    s=seq_from(g)
    if len(g)<150: continue
    st=stats(m,s,300); out[f'LP2_segment_{seg}']={k:st[k] for k in ('n_words','n_clauses','zN','zD','P_N')}
for k,v in out.items(): print(k, {a:(round(b,3) if isinstance(b,float) else b) for a,b in v.items()})
json.dump(out, open(ROOT+'lp2-structure/results/t170_diag.json','w'), indent=1, default=float)
